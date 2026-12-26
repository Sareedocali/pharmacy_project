from django.contrib.auth import views as auth
from django.urls import path
from . import views as v

urlpatterns = [
    path("", v.dashboard, name="dashboard"),
    path("medicines/", v.medicine_list, name="medicines"),
    path("stock/", v.medicine_list, {"mode": "stock"}, name="stock"),
    path("expiry/", v.medicine_list, {"mode": "expiry"}, name="expiry"),
    path("search/", v.medicine_list, {"mode": "search"}, name="search"),
    path("medicines/add/", v.medicine_form, name="add"),
    path("medicines/<int:pk>/edit/", v.medicine_form, name="edit"),
    path("medicines/<int:pk>/delete/", v.medicine_delete, name="delete"),
    path("sales/", v.sales, name="sales"),
    path("login/", auth.LoginView.as_view(template_name="login.html"), name="login"),
    path("logout/", auth.LogoutView.as_view(), name="logout"),
]
