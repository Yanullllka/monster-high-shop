from django.urls import path
from . import views

app_name = 'dolls'

urlpatterns = [
    path('doll/<slug:slug>/', views.doll_detail, name='doll_detail'),
    path('doll/<slug:slug>/like/', views.toggle_like, name='toggle_like'),
]