from . import views
from django.urls import path

urlpatterns = [
    path('cadastro/', views.cadastro, name='cadastro'),
    path('dashboard/', views.dashboard, name='dasboard'),
    path('estoque/', views.estoque, nome="estoque"),
]
