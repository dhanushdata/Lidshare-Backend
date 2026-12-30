from django.urls import path
from . import views

urlpatterns = [
    path('', views.lid_list, name='lid_list')
]