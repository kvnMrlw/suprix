from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Produto
from django.http import HttpResponse



@login_required
def cadastro(request):
    if request.method == "GET":
        return render(request, 'cadastro.html')
    elif request.method == "POST":

        produto = Produto(

        name = request.POST.get('name'),
        sku = request.POST.get('sku'),
        cost_price = request.POST.get('cost_price'),
        sale_price = request.POST.get('sale_price'),
        amount = request.POST.get('amount'),
        min_stock = request.POST.get('min_stock'),
        is_active = request.POST.get('is_active') == 'on',
        criado_por = request.user

        )

        produto.save()
  
        return redirect('dashboard')


@login_required
def dashboard(request):
    user = request.user
    return render(request, 'dashboard.html', {"user": user })


@login_required
def estoque(request):
    produto = Produto.objects.filter(criado_por = request.user)
    return render(request, 'estoque.html', {'produto': produto})


@login_required
def perfil(request):
    return render(request, 'perfil.html')