from django.urls import path
from . import views
urlpatterns=[path('',views.home,name='home'),path('shop/',views.shop,name='shop'),path('product/<slug:slug>/',views.product_detail,name='product_detail'),path('cart/',views.cart,name='cart'),path('cart/add/<int:pk>/',views.cart_add,name='cart_add'),path('cart/update/<int:pk>/',views.cart_update,name='cart_update'),path('cart/remove/<int:pk>/',views.cart_remove,name='cart_remove'),path('checkout/',views.checkout,name='checkout'),path('order/<str:number>/',views.order_success,name='order_success')]
