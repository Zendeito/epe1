from django.urls import path
from . import views

app_name = 'principal'

urlpatterns = [
    
    path('', views.main, name='index'),
    path('organizacion/<int:id>/', views.detalle, name='detalle'),
]
