import os
import django

# Django sozlamalarini yuklash
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from products.models import Category, Product

def populate():
    print("Ma'lumotlar bazasiga namuna mahsulotlar qo'shilmoqda...")

    # 1. Kategoriyalarni yaratish
    tech_cat, _ = Category.objects.get_or_create(name='Texnika', slug='texnika')
    phones_cat, _ = Category.objects.get_or_create(name='Smartfonlar', slug='smartfonlar')
    laptops_cat, _ = Category.objects.get_or_create(name='Noutbuklar', slug='noutbuklar')
    acc_cat, _ = Category.objects.get_or_create(name='Aksessuarlar', slug='aksessuarlar')

    # 2. Mahsulotlar ro'yxati
    products_data = [
        {
            'name': 'iPhone 15 Pro 128GB',
            'category': phones_cat,
            'price': 14500000,
            'description': 'Titan korpusli, A17 Pro protsessoriga ega flagman smartfon.',
            'is_available': True
        },
        {
            'name': 'Samsung Galaxy S24 Ultra',
            'category': phones_cat,
            'price': 15200000,
            'description': 'Galaxy AI va 200 MP kamerali eng kuchli Android smartfon.',
            'is_available': True
        },
        {
            'name': 'MacBook Air M2 13"',
            'category': laptops_cat,
            'price': 13800000,
            'description': 'Yengil, ingichka va M2 chipida ishlaydigan kuchli noutbuk.',
            'is_available': True
        },
        {
            'name': 'Asus ROG Strix G16',
            'category': laptops_cat,
            'price': 18500000,
            'description': 'Geymerlar uchun i7 va RTX 4060 videokartali noutbuk.',
            'is_available': True
        },
        {
            'name': 'AirPods Pro 2',
            'category': acc_cat,
            'price': 2900000,
            'description': 'Shovqinni bostirish (ANC) funksiyasiga ega simsiz quloqchin.',
            'is_available': True
        },
        {
            'name': 'Anker PowerBank 20000mAh',
            'category': acc_cat,
            'price': 650000,
            'description': 'Tezkor quvvatlash xususiyatiga ega tashqi akkumulyator.',
            'is_available': True
        },
    ]

    # 3. Bazasga saqlash
    for item in products_data:
        product, created = Product.objects.get_or_create(
            name=item['name'],
            defaults={
                'category': item['category'],
                'price': item['price'],
                'description': item['description'],
                'is_available': item['is_available']
            }
        )
        if created:
            print(f"Qo'shildi: {product.name}")
        else:
            print(f"Mavjud: {product.name}")

    print("Bajarildi! Baza namuna ma'lumotlar bilan to'ldirildi.")

if __name__ == '__main__':
    populate()