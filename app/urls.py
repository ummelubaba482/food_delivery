from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name="home"),
    path('restaurants/', views.restaurant_list, name="restaurant_list"),
    path('menu/<int:id>/', views.menu, name="menu"),
    path('add-to-cart/<int:id>/', views.add_to_cart, name="add_to_cart"),
    path('cart/', views.cart, name="cart"),
    path('place-order/', views.place_order, name="place_order"),
]
