from django.urls import path
from . import views
from .views import ListView, AddToCartView, CartView, FinalizePaymentView , ProductUpdateView

urlpatterns = [
    path('', views.ListView, name='list'),
    path('edit/<slug:slug>/', views.ProductUpdateView.as_view(), name='edit'),
    path("add-to-cart/<int:pk>/", AddToCartView.as_view(), name="add_to_cart"),
    path("cart/", CartView.as_view(), name="cart"),
    path("finalize/", FinalizePaymentView.as_view(), name="finalize"),
    path('<slug:slug>/', views.DetailView, name='detail'),
]
