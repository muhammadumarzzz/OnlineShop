import django_filters
from django.forms import TextInput, NumberInput, Select
from .models import Product, Category

class ProductFilter(django_filters.FilterSet):
    # Nomi bo'yicha qidiruv (katta-kichik harfga qaramasdan qidiradi)
    q = django_filters.CharFilter(
        field_name='name', 
        lookup_expr='icontains', 
        label='Qidiruv',
        widget=TextInput(attrs={'class': 'form-control', 'placeholder': 'Mahsulot nomini kiriting...'})
    )

    # Narx oralig'i (Minimal va Maksimal narx)
    min_price = django_filters.NumberFilter(
        field_name='price', 
        lookup_expr='gte', 
        label='Min narx',
        widget=NumberInput(attrs={'class': 'form-control', 'placeholder': 'dan'})
    )
    max_price = django_filters.NumberFilter(
        field_name='price', 
        lookup_expr='lte', 
        label='Max narx',
        widget=NumberInput(attrs={'class': 'form-control', 'placeholder': 'gacha'})
    )

    # Kategoriya bo'yicha saralash
    category = django_filters.ModelChoiceFilter(
        queryset=Category.objects.all(),
        label='Kategoriya',
        empty_label="Barchasi",
        widget=Select(attrs={'class': 'form-select'})
    )

    class Meta:
        model = Product
        fields = ['q', 'category', 'min_price', 'max_price']