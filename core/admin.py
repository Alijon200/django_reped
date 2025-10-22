from django.contrib import admin
from .models import Dish

# Register your models here.
@admin.register(Dish)
class DishAdmin(admin.ModelAdmin):
    list_display = ['name', 'definision', 'price', 'status', 'kategoriya', 'picture']
