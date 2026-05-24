from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register_page, name='register'),
    path('login/', views.login_page, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('cart/', views.cart, name='cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('orders/', views.orders, name='orders'),
    path('logout/', views.logout_page, name='logout'),

    path('add-to-cart/<int:id>/', views.add_to_cart, name='add_to_cart'),
]



urlpatterns += static(settings.MEDIA_URL,
document_root=settings.MEDIA_ROOT)