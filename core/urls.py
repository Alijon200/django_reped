from django.urls import path
from . import views


urlpatterns = [
    path('', views.all_meals, name='all_meals'),
    path('salads/', views.salads, name='salads'),
    path('meals/', views.all_meals, name='meals'),
    path('main-dishes/', views.main_dishes, name='main_dishes'),
    path('deserts/', views.deserts, name='deserts'),
    path('drinks/', views.drinks, name='drinks'),
]
