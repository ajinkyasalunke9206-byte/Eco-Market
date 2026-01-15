from django.shortcuts import render,redirect
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django.contrib.auth import authenticate, login,logout
from django.contrib.auth.decorators import login_required
from .models import Product
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import Order
# from .forms import profileForm
# from .models import UserProfile
# Create your views here.

def get_started(request):
    return render(request,'getstarted.html')
@login_required
def home(request):
    data = Product.objects.all()
    return render(request,'index.html',{'products':data})

def register_view(request):
    # Handle user signup
    if request.method == 'POST':
        # Process the signup form
        form = UserCreationForm(request.POST)
        # Validate and save the new user
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})

def login_view(request):
    # Handle user login
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        #it authenticate user and return user object
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('home')  # Redirect to a home page after login
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

def logout_view(request):
    # Handle user logout
    logout(request)
    return redirect('login')  # Redirect to login page after logout
@login_required
def cart(request):
    return render(request, 'cart.html')
def cart_success(request):
   
    return render(request, 'order-success.html') 


@csrf_exempt 
def save_order(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        
        ord_id = data.get('order_id')
        amt = data.get('amount')

        if request.user.is_authenticated:
            user_obj = request.user
        else:
            user_obj = None

        new_order = Order(order_id=ord_id, amount=amt, user=user_obj)
        new_order.save()
        
        return JsonResponse({'status': 'success'})
    
    return JsonResponse({'status': 'fail'})