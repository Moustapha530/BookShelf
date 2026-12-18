from django.db import models

class Author(models.Model):
    name = models.CharField(max_length=120, unique=True)
    
    
    def __str__(self) -> str:
        return self.name

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.ForeignKey(Author, on_delete=models.PROTECT, related_name='books', null=True)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    stock = models.PositiveBigIntegerField(default=0)
    is_available = models.BooleanField(default=True)

    def __str__(self) -> str:
        return self.title

    def reduce_stock(self, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError('Quantity to reduce must be positive.')
        if quantity > self.stock:
            raise ValueError('Not enough stock.')    

        self.stock -= quantity
        self.save(update_fields=['stock'])
        