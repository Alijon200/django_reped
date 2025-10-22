from django.shortcuts import render
from .models import Dish
# Create your views here.


def all_meals(request):
    meals = Dish.objects.all()
    return render(request, 'core/index.html', {'meals': meals})




def salads(request):
    salads = Dish.objects.filter(kategoriya='salad')
    return render(request, 'core/salads.html', {'salads': salads})



def main_dishes(request):
    main_dishes = Dish.objects.filter(kategoriya='main-dishes')
    return render(request, 'core/main_dishes.html', {'main_dishes': main_dishes})




def deserts(request):
    deserts = Dish.objects.filter(kategoriya='deserts')
    return render(request, 'core/deserts.html', {'deserts': deserts})




def drinks(request):
    drinks = Dish.objects.filter(kategoriya='drinks')
    return render(request, 'core/drinks.html', {'drinks': drinks})


