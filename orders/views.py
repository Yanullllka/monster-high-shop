from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Order, OrderItem
from dolls.models import Doll

@login_required
def order_create(request):
    cart = request.session.get('cart', {})
    
    if not cart:
        return redirect('cart:cart_detail')
    
    if request.method == 'POST':
        address = request.POST.get('address')
        phone = request.POST.get('phone')
        comment = request.POST.get('comment', '')
        
        total_price = 0
        for doll_id, quantity in cart.items():
            doll = Doll.objects.get(id=int(doll_id))
            total_price += doll.price * quantity
        
        order = Order.objects.create(
            user=request.user,
            address=address,
            phone=phone,
            comment=comment,
            total_price=total_price
        )
        
        for doll_id, quantity in cart.items():
            doll = Doll.objects.get(id=int(doll_id))
            OrderItem.objects.create(
                order=order,
                doll=doll,
                quantity=quantity,
                price=doll.price
            )
        
        request.session['cart'] = {}
        return redirect('/')
    
    return render(request, 'orders/order_create.html')