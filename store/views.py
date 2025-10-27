from django.shortcuts import render, redirect, get_object_or_404
from django.conf import settings
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from .models import Product, Order
import stripe

# Stripe configuration
stripe.api_key = settings.STRIPE_SECRET_KEY

# Home page
def home(request):
    query = request.GET.get('q', '')
    products = Product.objects.all().order_by('id')

    if query:
        products = products.filter(name__icontains=query)

# PAGINATION: 10 per page
    paginator = Paginator(products, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'store/home.html', {
        'page_obj': page_obj,
        'stripe_pub_key': settings.STRIPE_PUBLISHABLE_KEY,
        'query': query,
    })
    return render(request, 'store/home.html', {
        'products': products,
        'categories': categories,
        'selected_category': category,
        'query': query,
        'stripe_pub_key': settings.STRIPE_PUBLIC_KEY
    
    })

# Cart page
def cart_view(request):
    cart = request.session.get('cart', {})
    cart_items = []
    cart_total = 0
    for product_id_str, quantity in cart.items():
        try:
            product = Product.objects.get(id=int(product_id_str))
        except Product.DoesNotExist:
            continue
        total_price = product.price * quantity
        cart_total += total_price
        cart_items.append({
            'product': product,
            'quantity': quantity,
            'total_price': total_price
        })

    context = {'cart_items': cart_items, 'cart_total': cart_total}
    return render(request, 'store/cart.html', context)

# Add item to cart
def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})
    cart[str(product_id)] = cart.get(str(product_id), 0) + 1
    request.session['cart'] = cart
    return redirect('cart')

# Remove item from cart
def remove_from_cart(request, item_id):
    cart = request.session.get('cart', {})
    if str(item_id) in cart:
        del cart[str(item_id)]
    request.session['cart'] = cart
    return redirect('cart')

# Checkout page
def checkout(request):
    cart = request.session.get('cart', {})
    if not cart:
        return render(request, 'store/checkout.html', {'message': 'Your cart is empty.'})

    cart_items = []
    cart_total = 0
    for product_id_str, quantity in cart.items():
        try:
            product = Product.objects.get(id=int(product_id_str))
        except Product.DoesNotExist:
            continue
        total_price = product.price * quantity
        cart_total += total_price
        cart_items.append({'product': product, 'quantity': quantity, 'total_price': total_price})

    return render(request, 'store/checkout.html', {
        'cart_items': cart_items,
        'cart_total': cart_total,
        'stripe_pub_key': settings.STRIPE_PUBLIC_KEY
    })

# Create Stripe checkout session
@csrf_exempt
def create_checkout_session(request):
    cart = request.session.get('cart', {})
    if not cart:
        return redirect('cart')

    line_items = []
    for product_id, quantity in cart.items():
        try:
            product = Product.objects.get(id=product_id)
        except Product.DoesNotExist:
            continue

        line_items.append({
            'price_data': {
                'currency': 'usd',
                'product_data': {'name': product.name},
                'unit_amount': int(product.price * 100),
            },
            'quantity': quantity,
        })

    session = stripe.checkout.Session.create(
        payment_method_types=['card'],
        line_items=line_items,
        mode='payment',
        success_url=request.build_absolute_uri('/success/'),
        cancel_url=request.build_absolute_uri('/cancel/'),
    )
    return redirect(session.url)

# Payment success
@login_required
def payment_success(request):
    cart = request.session.get('cart', {})
    if cart:
        for product_id, quantity in cart.items():
            try:
                product = Product.objects.get(id=product_id)
                Order.objects.create(
                    user=request.user,
                    product=product,
                    quantity=quantity,
                    total_price=product.price * quantity,
                )
            except Product.DoesNotExist:
                continue
        request.session['cart'] = {}
    return render(request, 'store/success.html')

# Payment cancel
def payment_cancel(request):
    return render(request, 'store/cancel.html')

# Signup view
def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'store/signup.html', {'form': form})

# Profile view (Order History)
@login_required
def profile_view(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'store/profile.html', {'orders': orders})
