from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Product, Order, OrderItem


#корзина в сессии

def _get_cart(session):
    cart = session.get('cart')
    if cart is None:
        cart = {}
        session['cart'] = cart
    return cart


def cart_add(request, product_id):
    cart = _get_cart(request.session)
    cart[str(product_id)] = cart.get(str(product_id), 0) + 1
    request.session.modified = True
    messages.success(request, "Added to cart")
    return redirect('cart_detail')


def cart_remove(request, product_id):
    cart = _get_cart(request.session)
    cart.pop(str(product_id), None)
    request.session.modified = True
    return redirect('cart_detail')


def cart_detail(request):
    cart = _get_cart(request.session)
    items = []
    total = 0

    for product_id, qty in cart.items():
        product = get_object_or_404(Product, pk=product_id)
        line_total = product.price * qty
        total += line_total
        items.append({
            "product": product,
            "quantity": qty,
            "line_total": line_total,
        })

    context = {
        "items": items,
        "total": total,
    }
    return render(request, "shop/cart.html", context)


# витрина

def product_list(request):
    products = Product.objects.all().order_by('name')
    return render(request, "shop/product_list.html", {"products": products})


# оформление заказа

def checkout(request):

    cart = _get_cart(request.session)

    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")

        if not name or not email:
            messages.error(request, "Name and email are required")
            return redirect('checkout')

        # создаём заказ
        order = Order.objects.create(
            customer_name=name,
            customer_email=email,
            user=request.user if request.user.is_authenticated else None
        )

        # создаём строки заказа
        for product_id, qty in cart.items():
            product = get_object_or_404(Product, pk=product_id)
            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=qty
            )

        request.session['cart'] = {}
        request.session.modified = True

        return render(request, "shop/thank_you.html", {"order": order})

    # GET:
    return render(request, "shop/checkout.html")
