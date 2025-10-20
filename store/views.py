from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Car, Cart, CartItem


def car_list(request):
    """Главная страница с каталогом автомобилей"""
    cars = Car.objects.all()
    return render(request, 'store/car_list.html', {'cars': cars})


@login_required
def add_to_cart(request, car_id):
    """Добавление автомобиля в корзину"""
    car = get_object_or_404(Car, id=car_id)

    # Получаем или создаем корзину для пользователя
    cart, created = Cart.objects.get_or_create(user=request.user)

    # Проверяем, есть ли уже такой товар в корзине
    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        car=car,
        defaults={'quantity': int(request.POST.get('quantity', 1))}
    )

    if not created:
        cart_item.quantity += int(request.POST.get('quantity', 1))
        cart_item.save()

    messages.success(request, f"✅ {car.name} добавлен в корзину!")
    return redirect('store:car_list')


@login_required
def remove_from_cart(request, item_id):
    """Удаление товара из корзины"""
    cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    car_name = cart_item.car.name
    cart_item.delete()

    messages.success(request, f"🗑️ {car_name} удален из корзины!")
    return redirect('store:cart_detail')


@login_required
def cart_detail(request):
    """Страница корзины"""
    cart, created = Cart.objects.get_or_create(user=request.user)
    cart_items = cart.cart_items.all()

    return render(request, 'store/cart.html', {
        'cart': cart,
        'cart_items': cart_items
    })


@login_required
def update_cart_item(request, item_id):
    """Обновление количества товара в корзине"""
    cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    quantity = int(request.POST.get('quantity', 1))

    if quantity > 0:
        cart_item.quantity = quantity
        cart_item.save()
        messages.success(request, f"🔄 Количество обновлено!")
    else:
        cart_item.delete()
        messages.success(request, f"🗑️ Товар удален из корзины!")

    return redirect('store:cart_detail')