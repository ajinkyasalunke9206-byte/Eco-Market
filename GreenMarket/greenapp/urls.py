from django.urls import path
from . import views
from . import views

urlpatterns = [
    path('', views.get_started, name='get_started'),   # ✅ FIRST PAGE
  path('login/', views.login_view, name='login'),
path('register/', views.register_view, name='register'),
# ... other paths
    path('register/login.html', views.login_view, name='login'),
    path('home/', views.home, name='home'),   # ✅ PROTECTED
    path('home/cart.html/', views.cart,name='cart'),
    path('cart/cart-success.html/',views.cart_success, name='cart-success'),
    path('logout/', views.logout_view, name='logout'),
    path('save-order/', views.save_order, name='save_order'),
]
