from django.db import models

# Create your models here.
class Dish(models.Model):
    name = models.CharField(max_length=100)
    definision = models.TextField()
    price = models.DecimalField(max_digits=5, decimal_places=2)
    status = models.BooleanField(choices=[(True, 'Available'), (False, 'Not Available')], default=True)
    kategoriya = models.CharField(max_length=100, choices=[
        ('salad', 'Salads'),
        ('main-dishes',  'Main Dishes'),
        ('deserts', 'Deserts'),
        ('drinks', 'Drinks'),

    ])
    picture = models.ImageField(upload_to='image/')