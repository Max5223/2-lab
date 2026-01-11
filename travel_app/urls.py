from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('plan/', views.travel_plan, name='travel_plan'),
    path('success/', views.success, name='success'),
    path('settings/', views.settings, name='settings'),
]