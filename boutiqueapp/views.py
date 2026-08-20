from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

from .models import Product, Cart, CartItem, Order, OrderItem, Review

@login_required
def home(request):
    return render(request, 'home.html')


def about(request):
    return render(request, 'about.html')


def contact(request):
    return render(request, 'contact.html')


def product_list(request):
    products = Product.objects.filter(available=True)

    return render(
        request,
        'products.html',
        {'products': products}
    )


def category_products(request, category):
    products = Product.objects.filter(
        category__iexact=category,
        available=True
    )

    return render(
        request,
        'category_products.html',
        {
            'products': products,
            'category': category
        }
    )


def product_detail(request, product_id):
    product = Product.objects.get(id=product_id)

    return render(
        request,
        'product_detail.html',
        {'product': product}
    )


def login_view(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect('home')

        else:

            return render(
                request,
                'login.html',
                {
                    'error': 'Invalid username or password.'
                }
            )

    return render(request, 'login.html')

def register_view(request):
    if request.method == 'POST':

        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            return render(
                request,
                'register.html',
                {'error': 'Passwords do not match.'}
            )

        if User.objects.filter(username=username).exists():
            return render(
                request,
                'register.html',
                {'error': 'Username already exists.'}
            )

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        login(request, user)
        return redirect('checkout')

    return render(request, 'register.html')

def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def add_to_cart(request, product_id):

    product = get_object_or_404(
        Product,
        id=product_id
    )

    cart, created = Cart.objects.get_or_create(
        user=request.user
    )

    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect('cart')


@login_required
def cart_view(request):

    cart, created = Cart.objects.get_or_create(
        user=request.user
    )

    cart_items = cart.items.all()

    total = sum(
        item.product.price * item.quantity
        for item in cart_items
    )

    return render(
        request,
        'cart.html',
        {
            'cart_items': cart_items,
            'total': total
        }
    )


@login_required
def checkout_view(request):

    cart, created = Cart.objects.get_or_create(
        user=request.user
    )

    items = cart.items.all()

    total = sum(
        item.product.price * item.quantity
        for item in items
    )

    if request.method == 'POST':

        order = Order.objects.create(
            user=request.user,
            full_name=request.POST.get('full_name'),
            phone=request.POST.get('phone'),
            address=request.POST.get('address'),
            city=request.POST.get('city'),
            pincode=request.POST.get('pincode'),
            total_amount=total
        )

        for item in items:

            OrderItem.objects.create(
                order=order,
                product=item.product,
                quantity=item.quantity,
                price=item.product.price
            )

        cart.items.all().delete()

        return redirect('order_success')

    return render(
        request,
        'checkout.html',
        {
            'items': items,
            'total': total
        }
    )
    
def order_success(request):
    return render(request, 'order_success.html')

@login_required
def my_orders(request):
    orders = Order.objects.filter(
        user=request.user
    ).order_by('-created_at')

    return render(
        request,
        'my_orders.html',
        {
            'orders': orders
        }
    )
    
@login_required
def add_review(request):

    if request.method == 'POST':

        product_id = request.POST.get('product_id')
        rating = request.POST.get('rating')
        comment = request.POST.get('comment')

        product = get_object_or_404(
            Product,
            id=product_id
        )

        # Check whether the customer purchased this product
        purchased = OrderItem.objects.filter(
            order__user=request.user,
            product=product
        ).exists()

        if not purchased:
            return redirect('order_success')

        Review.objects.create(
            user=request.user,
            product=product,
            rating=rating,
            comment=comment
        )

        return redirect('order_success')

    purchased_items = OrderItem.objects.filter(
        order__user=request.user
    ).select_related('product')

    products = []

    for item in purchased_items:
        if item.product not in products:
            products.append(item.product)

    return render(
        request,
        'review.html',
        {
            'products': products
        }
    )
    
@login_required
def order_detail(request, order_id):
    order = get_object_or_404(
        Order,
        id=order_id,
        user=request.user
    )

    return render(
        request,
        'order_detail.html',
        {
            'order': order
        }
    )
    
@login_required
def remove_from_cart(request, item_id):
    item = get_object_or_404(
        CartItem,
        id=item_id,
        cart__user=request.user
    )

    item.delete()

    return redirect('cart')

@login_required
def update_cart(request, item_id, action):
    item = get_object_or_404(
        CartItem,
        id=item_id,
        cart__user=request.user
    )

    if action == 'increase':
        item.quantity += 1
        item.save()

    elif action == 'decrease':
        if item.quantity > 1:
            item.quantity -= 1
            item.save()
        else:
            item.delete()

    return redirect('cart')