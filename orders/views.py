from django.shortcuts import render, redirect, get_object_or_404
from products.models import Product
from .models import Cart, CartItem, Order, OrderItem
from django.contrib import messages


def _get_cart(request):
    if not request.session.session_key:
        request.session.create()
    session_id = request.session.session_key
    
    if request.user.is_authenticated:
        cart, _ = Cart.objects.get_or_create(user=request.user)
    else:
        cart, _ = Cart.objects.get_or_create(session_id=session_id)
    return cart

def cart_detail(request):
    cart = _get_cart(request)
    items = cart.items.all()
    total = sum(item.get_total_price() for item in items)
    
    context = {
        'cart': cart,
        'items': items,
        'total': total,
    }
    return render(request, 'orders/cart_detail.html', context)

def cart_add(request, product_id):
    cart = _get_cart(request)
    product = get_object_or_404(Product, id=product_id)
    
    item, created = CartItem.objects.get_or_create(cart=cart, product=product)
    if not created:
        item.quantity += 1
        item.save()
        messages.success(request, f"{product.name} miqdori oshirildi.")
    else:
        messages.success(request, f"{product.name} savatga qo'shildi.")
        
    return redirect('orders:cart_detail')

def cart_remove(request, item_id):
    cart = _get_cart(request)
    item = get_object_or_404(CartItem, id=item_id, cart=cart)
    item.delete()
    messages.info(request, "Mahsulot savatdan olib tashlandi.")
    return redirect('orders:cart_detail')

def checkout(request):
    cart = _get_cart(request)
    items = cart.items.all()
    if not items:
        messages.warning(request, "Savatingiz bo'sh!")
        return redirect('products:product_list')

    total = sum(item.get_total_price() for item in items)

    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        phone = request.POST.get('phone')
        address = request.POST.get('address')

        order = Order.objects.create(
            user=request.user if request.user.is_authenticated else None,
            full_name=full_name,
            phone=phone,
            address=address,
            total_price=total
        )

        for item in items:
            OrderItem.objects.create(
                order=order,
                product=item.product,
                price=item.product.discount_price if item.product.discount_price else item.product.price,
                quantity=item.quantity
            )
        
        items.delete()  # Savatni tozalash
        messages.success(request, f"Buyurtmangiz qabul qilindi! Buyurtma ID: #{order.id}")
        return render(request, 'orders/order_success.html', {'order': order})

    return render(request, 'orders/checkout.html', {'cart': cart, 'items': items, 'total': total})


import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.views import View
from .models import Order

@method_decorator(csrf_exempt, name='dispatch')
class OrderClickView(View):
    def post(self, request, *args, **kwargs):
        # Click yuborgan POST ma'lumotlarini olish
        data = request.POST if request.POST else json.loads(request.body or '{}')
        
        click_trans_id = data.get('click_trans_id')
        service_id = data.get('service_id')
        order_id = data.get('merchant_trans_id')
        amount = data.get('amount')
        action = data.get('action') # 0 - Prepare, 1 - Complete
        error = data.get('error')

        try:
            order = Order.objects.get(id=order_id)
        except Order.DoesNotExist:
            return JsonResponse({'error': -5, 'error_note': 'Order not found'})

        if float(order.total_price) != float(amount):
            return JsonResponse({'error': -2, 'error_note': 'Incorrect parameter amount'})

        # Action = 0 (Prepare - Tekshirish)
        if str(action) == '0':
            return JsonResponse({
                'click_trans_id': click_trans_id,
                'merchant_trans_id': order_id,
                'merchant_prepare_id': order_id,
                'error': 0,
                'error_note': 'Success'
            })

        # Action = 1 (Complete - To'lovni tasdiqlash)
        elif str(action) == '1':
            if str(error) == '0':
                order.status = 'Processing'  # Buyurtma holatini yangilash
                order.save()
                return JsonResponse({
                    'click_trans_id': click_trans_id,
                    'merchant_trans_id': order_id,
                    'merchant_confirm_id': order_id,
                    'error': 0,
                    'error_note': 'Success'
                })
            else:
                return JsonResponse({'error': -4, 'error_note': 'Failed to charge'})

        return JsonResponse({'error': -3, 'error_note': 'Action not found'})