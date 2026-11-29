from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Produto
from django.http import HttpResponse
from django.views.decorators.http import require_POST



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
  
        return redirect('estoque')


@login_required
def dashboard(request):
    user = request.user
    preco_custo = Produto.objects.filter(criado_por = request.user).values_list('cost_price', flat=True)
    produtos = Produto.objects.filter(criado_por = request.user)

    cont = 0

    for i in produtos:
        if i.min_stock >= i.amount:
            cont += 1
    # fazer esse fix para corrigir o valor total do estoque
    def valor_estoque():
        price_product = 0
        for p in preco_custo:
            price_product += p


    def maior_lucro():
        return max(Produto.objects.all(), key=lambda p: p.lucro_unitario)
    
    maior = maior_lucro()
    price_product = valor_estoque()

    return render(request, 'dashboard.html', {"user": user, 'price_product': price_product, "maior": maior, "cont": cont})

    


@login_required
def estoque(request):
    produtos = Produto.objects.filter(criado_por = request.user)

    cont = 0

    for p in produtos:
        cont += 1
    

    return render(request, 'estoque.html', {'produto': produtos, 'cont': cont})


@login_required
def perfil(request):
    return render(request, 'perfil.html')


@login_required
@require_POST
def excluir(request, id):
    Produto.objects.filter(criado_por=request.user, id=id).delete()
    return redirect('estoque')

    
