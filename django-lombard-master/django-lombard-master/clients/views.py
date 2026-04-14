from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Client
from contracts.models import Contract
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404
from datetime import *

def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        full_name = request.POST.get('full_name')
        phone = request.POST.get('phone')
        email = request.POST.get('email', '')
        
        required_fields = [username, password, full_name, phone]
        if not all(required_fields):
            messages.error(request, 'Заполните все обязательные поля')
            return render(request, 'clients/register.html', {'data': request.POST})
        
        try:
            user = User.objects.create_user(
                username=username,
                password=password,
                email=email
            )
            
            client = Client.objects.create(
                user=user,
                full_name=full_name,
                phone=phone,
                email=email,
            )
            
            login(request, user)
            messages.success(request, 'Регистрация успешна!')
            return redirect('clients:profile')
            
        except Exception as e:
            messages.error(request, f'Ошибка: {e}')
            return render(request, 'clients/register.html', {'data': request.POST})
    
    return render(request, 'clients/register.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, 'Вы вошли в систему')
            return redirect('clients:profile')
        else:
            messages.error(request, 'Неверный логин или пароль')
    
    return render(request, 'clients/login.html')

def logout_view(request):
    logout(request)
    messages.success(request, 'Вы вышли из системы')
    return redirect('clients:register')


@login_required
def profile(request):
    client = request.user.client_profile
    contracts = client.contracts.all()  
    
    return render(request, 'clients/profile.html', {
        'client': client,
        'contracts': contracts
    })

@login_required
def buyout(request, pk):
    contract = get_object_or_404(Contract, pk=pk)
    
    client = request.user.client_profile
    if client != contract.client:
        return redirect('clients:profile')
    
    if contract.status != 'active':
        messages.error(request, 'Можно выкупить только активный договор')
        return redirect('clients:profile')
    
    contract.paid_date = date.today()
    contract.paid_amount = contract.current_debt()  
    contract.status = 'paid'
    contract.save()

    messages.success(request, f'Договор №{contract.contract_number} успешно выкуплен')
    return redirect('clients:profile')


@login_required
def extend(request, pk):
    contract = get_object_or_404(Contract, pk=pk)
    
    client = request.user.client_profile
    if client != contract.client:
        return redirect('clients:profile')
    
    if contract.status != 'active':
        messages.error(request, 'Можно продлить только активный договор')
        return redirect('clients:profile')
    
    days_left = (contract.return_date - date.today()).days
    
    if days_left > 30:
        messages.error(
            request, 
            f'До окончания договора осталось {days_left} дней. '
            'Продлить можно не ранее чем за 30 дней до окончания.'
        )
        return redirect('clients:profile')
    
    contract.return_date += timedelta(days=30)
    
    days = (contract.return_date - contract.issue_date).days
    contract.total_return = contract.loan_amount * (1 + contract.interest_rate/100 * days)
    
    contract.save()
    
    messages.success(
        request, 
        f'Договор №{contract.contract_number} продлен до {contract.return_date.strftime("%d.%m.%Y")}'
    )
    return redirect('clients:profile')