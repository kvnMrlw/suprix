from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.contrib.auth import login as log
from django.http import HttpResponse
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required


def register(request):
    if request.method == 'GET':
        status = request.GET.get('status')
        return render(request, "register.html", {'status': status})
    
    elif request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        email_exists = User.objects.filter(email=email).first()
        if email_exists:
            return redirect('/auth/register/?status=1')
        if password != confirm_password:
            return redirect('/auth/register/?status=0')

        user = User.objects.create_user(username=name, email=email, password=password)

        return HttpResponse('Cadastro reaalizado com sucesso!')
        

    

def login(request):
    if request.method == 'GET':
        return render(request, "login.html")
    elif request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        user = authenticate(email=email, password=password)

        if user:
            log(request, user)
            return redirect('/auth/plataforma')
        else:
            return HttpResponse('Usuario ou senha incorreto!')  


def logout_view(request):
    logout(request)
    redirect('login')

    return redirect('login')


@login_required
def plataforma(request):
    return render(request, "plataforma.html")