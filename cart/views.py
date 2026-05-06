from django.shortcuts import render, redirect, get_object_or_404
from dolls.models import Doll

def cart_detail(request):
    cart = request.session.get('cart', {})
    cart_items = []
    total_price = 0
    
    for doll_id, quantity in cart.items():
        doll = get_object_or_404(Doll, id=int(doll_id))
        item_total = doll.price * quantity
        total_price += item_total
        cart_items.append({
            'doll': doll,
            'quantity': quantity,
            'total_price': item_total,
        })
    
    return render(request, 'cart/cart_detail.html', {
        'cart_items': cart_items,
        'total_price': total_price,
    })

def cart_add(request, doll_id):
    cart = request.session.get('cart', {})
    cart[str(doll_id)] = cart.get(str(doll_id), 0) + 1
    request.session['cart'] = cart
    return redirect('cart:cart_detail')

def cart_remove(request, doll_id):
    cart = request.session.get('cart', {})
    if str(doll_id) in cart:
        del cart[str(doll_id)]
        request.session['cart'] = cart
    return redirect('cart:cart_detail')

def cart_update(request, doll_id):
    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 1))
        cart = request.session.get('cart', {})
        if quantity > 0:
            cart[str(doll_id)] = quantity
        else:
            cart.pop(str(doll_id), None)
        request.session['cart'] = cart
    return redirect('cart:cart_detail')