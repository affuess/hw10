from django.db import models

class Customer(models.Model):
    first_name = models.CharField(max_length=50, verbose_name="Ім'я покупця")
    last_name = models.CharField(max_length=50, verbose_name="Прізвище покупця")
    email = models.EmailField(unique=True, verbose_name="Email")

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Seller(models.Model):
    first_name = models.CharField(max_length=50, verbose_name="Ім'я продавця")
    last_name = models.CharField(max_length=50, verbose_name="Прізвище продавця")
    commission = models.DecimalField(max_digits=4, decimal_places=2, verbose_name="Відсоток комісії")

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Product(models.Model):
    name = models.CharField(max_length=100, verbose_name="Назва товару")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Ціна")

    def __str__(self):
        return self.name

class Sale(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='sales', verbose_name="Покупець")
    seller = models.ForeignKey(Seller, on_delete=models.CASCADE, related_name='sales', verbose_name="Продавець")
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='sales', verbose_name="Товар")
    quantity = models.PositiveIntegerField(default=1, verbose_name="Кількість")
    sale_date = models.DateField(verbose_name="Дата продажу")

    @property
    def total_price(self):
        return self.product.price * self.quantity

    def __str__(self):
        return f"Продаж №{self.id} — {self.product.name} (x{self.quantity})"