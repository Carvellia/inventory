# Views for the inventory app
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Product

# View all products
@login_required
def product_list(request):
    products = Product.objects.all()
    context = {'products': products}
    return render(request, 'inventory/product_list.html', context)

# Search products by ProductNumber
@login_required
def product_search(request):
    query = request.GET.get('q', '')
    results = []
    if query:
        results = Product.objects.filter(ProductNumber__icontains=query)
    context = {'results': results, 'query': query}
    return render(request, 'inventory/product_search.html', context)
