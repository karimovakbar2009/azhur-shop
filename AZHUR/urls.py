
from django.urls import path
from django.urls import path
from . import views


from django.urls import path
from .views import *
from django.contrib.auth.views import LogoutView


urlpatterns = [
    path('', home, name='home'),
    path('category/<int:pk>/', content_by_category, name='category' ),
    path('', home, name='homegender'),
    path('product/<int:pk>/', product_detail, name = 'product_detail'),
    path('login/', LoginUserView.as_view(), name='login'),
    path('logout/', logout_user_view, name='logout'),
    path('registration/', register_user_view, name='register'),
    path('cart/add/<int:product_id>/', cart_add, name='cart_add'),
    path('cart/', cart_detail, name='cart_detail'),
    path('cart/remove/<int:product_id>/', cart_remove, name='cart_remove'),

]

