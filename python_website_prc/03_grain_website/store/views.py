from django.shortcuts import render, redirect
from .models import *
from .forms import *
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

def home(request):
    products = Product.objects.all()
    return render(request, 'home.html', {'products': products})


def register_page(request):
    form = RegisterForm()

    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')

    return render(request, 'register.html', {'form': form})


def login_page(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(username=username, password=password)

        if user:
            login(request, user)
            return redirect('dashboard')

    return render(request, 'login.html')


@login_required
def dashboard(request):
    return render(request, 'dashboard.html')


@login_required
def add_to_cart(request, id):
    product = Product.objects.get(id=id)

    Cart.objects.create(
        user=request.user,
        product=product
    )

    return redirect('cart')


@login_required
def cart(request):
    cart_items = Cart.objects.filter(user=request.user)

    total = 0

    for item in cart_items:
        total += item.total_price()

    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total': total
    })


@login_required
def checkout(request):
    cart_items = Cart.objects.filter(user=request.user)

    total = 0

    for item in cart_items:
        total += item.total_price()

    if request.method == 'POST':
        address = request.POST['address']
        phone = request.POST['phone']

        Order.objects.create(
            user=request.user,
            total=total,
            address=address,
            phone=phone
        )

        cart_items.delete()

        return redirect('orders')

    return render(request, 'checkout.html', {'total': total})


@login_required
def orders(request):
    orders = Order.objects.filter(user=request.user)
    return render(request, 'orders.html', {'orders': orders})


def logout_page(request):
    logout(request)
    return redirect('login')