from django.db import models

class Medicine(models.Model):
    name = models.CharField("Medicine name", max_length=100)
    category = models.CharField(max_length=60)
    stock = models.PositiveIntegerField(default=0)
    price = models.DecimalField("Price (USD)", max_digits=8, decimal_places=2)
    expiry_date = models.DateField()

    def __str__(self):
        return self.name

class Sale(models.Model):
    medicine = models.ForeignKey(Medicine, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField()
    total = models.DecimalField(max_digits=10, decimal_places=2, editable=False)
    sold_at = models.DateTimeField(auto_now_add=True)
