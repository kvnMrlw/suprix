from . import views
from django.urls import path

urlpatterns = [
    path('cadastro/', views.cadastro, name='cadastro'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('estoque/', views.estoque, name="estoque"),

    path('excluir/<int:id>', views.excluir, name='excluir')


]
