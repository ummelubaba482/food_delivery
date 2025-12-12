from django.shortcuts import render, redirect
from .models import Restaurant, FoodItem, Cart, Order
from django.contrib.auth.decorators import login_required

def home(request):
    return render(request, "home.html")

def restaurant_list(request):
    restaurants = Restaurant.objects.all()
    return render(request, "restaurant_list.html", {"restaurants": restaurants})

def menu(request, id):
    foods = FoodItem.objects.filter(restaurant_id=id)
    return render(request, "menu.html", {"foods": foods})

@login_required
def add_to_cart(request, id):
    food = FoodItem.objects.get(id=id)
    cart_item, created = Cart.objects.get_or_create(user=request.user, food=food)
    cart_item.quantity += 1
    cart_item.save()
    return redirect("cart")

@login_required
def cart(request):
    items = Cart.objects.filter(user=request.user)
    total = sum(i.total() for i in items)
    return render(request, "cart.html", {"items": items, "total": total})

@login_required
def place_order(request):
    items = Cart.objects.filter(user=request.user)
    total = sum(i.total() for i in items)
    Order.objects.create(user=request.user, total_amount=total)
    items.delete()
    return render(request, "orders.html", {"total": total})
