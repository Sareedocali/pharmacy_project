from datetime import timedelta
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import ProtectedError
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.views.decorators.http import require_POST
from .forms import MedicineForm, SaleForm
from .models import Medicine, Sale

def soon():
    return timezone.localdate() + timedelta(days=90)

@login_required
def dashboard(request):
    m = Medicine.objects.all()
    return render(request, "dashboard.html", {
        "total": m.count(), "in_stock": m.filter(stock__gt=0).count(),
        "sales": Sale.objects.count(), "expiring": m.filter(expiry_date__lte=soon()).count(),
        "medicines": m.order_by("-id")[:5]})

@login_required
def medicine_list(request, mode="all"):
    m = Medicine.objects.order_by("name")
    q = request.GET.get("q", "")
    if q:
        m = m.filter(name__icontains=q)
    title = "Medicines"
    if mode == "stock":
        m, title = m.order_by("stock"), "Stock"
    elif mode == "expiry":
        m, title = m.filter(expiry_date__lte=soon()).order_by("expiry_date"), "Expired or expiring in 90 days"
    elif mode == "search":
        title = "Search medicine"
    return render(request, "medicines.html", {"medicines": m, "title": title, "q": q, "mode": mode})

@login_required
def medicine_form(request, pk=None):
    obj = get_object_or_404(Medicine, pk=pk) if pk else None
    form = MedicineForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        messages.success(request, "Medicine saved.")
        return redirect("medicines")
    return render(request, "form.html", {"form": form, "title": "Edit medicine" if pk else "Add medicine"})

@login_required
@require_POST
def medicine_delete(request, pk):
    try:
        get_object_or_404(Medicine, pk=pk).delete()
        messages.success(request, "Medicine deleted.")
    except ProtectedError:
        messages.error(request, "This medicine has sales, so it cannot be deleted.")
    return redirect("medicines")

@login_required
def sales(request):
    form = SaleForm(request.POST or None)
    if form.is_valid():
        with transaction.atomic():
            sale = form.save(commit=False)
            med = Medicine.objects.select_for_update().get(pk=sale.medicine.pk)
            if med.expiry_date < timezone.localdate():
                form.add_error("medicine", "This medicine has expired.")
            elif sale.quantity > med.stock:
                form.add_error("quantity", f"Only {med.stock} left in stock.")
            else:
                med.stock -= sale.quantity
                med.save()
                sale.total = med.price * sale.quantity
                sale.save()
                messages.success(request, "Sale recorded.")
                return redirect("sales")
    return render(request, "sales.html", {"form": form, "sales": Sale.objects.select_related("medicine").order_by("-id")[:50]})
