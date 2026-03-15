# URL patterns for the inventory app
from django.urls import path
from . import views

urlpatterns = [
    path('products/', views.product_list, name='product-list'),
    path('products/search/', views.product_search, name='product-search'),
]
