from django.shortcuts import render, get_object_or_404
from .models import Category, Product
from .filters import ProductFilter

def product_list(request):
    products = Product.objects.filter(is_available=True)
    
    # Filterni ishga tushiramiz
    product_filter = ProductFilter(request.GET, queryset=products)
    filtered_products = product_filter.qs

    categories = Category.objects.all()

    context = {
        'filter': product_filter,
        'products': filtered_products,
        'categories': categories,
    }
    return render(request, 'products/product_list.html', context)

def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, is_available=True)
    context = {
        'product': product,
    }
    return render(request, 'products/product_detail.html', context)