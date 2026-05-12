from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Order, OrderItem
from .forms import OrderForm
from dolls.models import Doll

@login_required
def order_create(request):
    cart = request.session.get('cart', {})
    
    if not cart:
        messages.warning(request, 'Ваша корзина пуста. Добавьте товары перед оформлением заказа.')
        return redirect('cart:cart_detail')
    
    if request.method == 'POST':
        form = OrderForm(request.POST)
        
        if form.is_valid():
            address = form.cleaned_data['address']
            phone = form.cleaned_data['phone']
            comment = form.cleaned_data['comment']
            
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
            
            messages.success(request, f'Заказ #{order.id} успешно оформлен! Наш менеджер свяжется с вами в ближайшее время.')
            return redirect('users:my_orders')
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки в форме.')
    else:
        form = OrderForm()
    
    cart_items = []
    total_price = 0
    for doll_id, quantity in cart.items():
        doll = Doll.objects.get(id=int(doll_id))
        item_total = doll.price * quantity
        total_price += item_total
        cart_items.append({
            'doll': doll,
            'quantity': quantity,
            'total_price': item_total,
        })
    
    return render(request, 'orders/order_create.html', {
        'form': form,
        'cart_items': cart_items,
        'total_price': total_price,
    })