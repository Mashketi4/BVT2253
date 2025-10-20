from django.urls import path
from . import views

app_name = 'store'

urlpatterns = [
    path('', views.car_list, name='car_list'),
    path('cart/', views.cart_detail, name='cart_detail'),
    path('cart/add/<int:car_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/remove/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('cart/update/<int:item_id>/', views.update_cart_item, name='update_cart_item'),
]