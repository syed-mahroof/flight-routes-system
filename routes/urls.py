from django.urls import path
from . import views

urlpatterns = [
    path('', views.add_airport, name='add_airport'),
    path('path/', views.find_path, name='find_path'),
    path('longest/', views.longest_path, name='longest_path'),
    path('shortest/', views.shortest_path, name='shortest_path'),
]