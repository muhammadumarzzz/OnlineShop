import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'django-insecure-your-secret-key-here'

DEBUG = True

ALLOWED_HOSTS = []

# Ilovalar ro'yxati
INSTALLED_APPS = [
    'jazzmin',

    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Uchinchi tomon kutubxonalari
    'crispy_forms',
    'crispy_bootstrap5',
    'clickuz',
    'django_filters',

    # Bizning loyiha ilovalari
    'products',
    'orders',
    'users',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'config.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [os.path.join(BASE_DIR, 'templates')],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'config.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = 'uz-uz'
TIME_ZONE = 'Asia/Tashkent'
USE_I18N = True
USE_TZ = True

# Statik va Media fayllar sozlamalari
STATIC_URL = '/static/'
STATICFILES_DIRS = [os.path.join(BASE_DIR, 'static')]
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')

MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

CRISPY_ALLOWED_TEMPLATE_PACKS = "bootstrap5"
CRISPY_TEMPLATE_PACK = "bootstrap5"


# CLICK PAYMENT SETTINGS
CLICK_SETTINGS = {
    'SERVICE_ID': 'YOUR_SERVICE_ID',      # Click Merchant-dagi Service ID
    'MERCHANT_ID': 'YOUR_MERCHANT_ID',    # Merchant ID
    'SECRET_KEY': 'YOUR_SECRET_KEY',      # Secret Key
    'MERCHANT_USER_ID': 'YOUR_USER_ID',  # Merchant User ID
}


# JAZZMIN DASHBOARD SETTINGS
JAZZMIN_SETTINGS = {
    # Sayt sarlavhasi va brend nomi
    "site_title": "Online Do'kon Admin",
    "site_header": "Online Do'kon",
    "site_brand": "Do'kon Boshqaruvi",
    "welcome_sign": "Online do'kon admin paneliga xush kelibsiz!",
    "copyright": "Online Shop LLC",

    # Qidiruv menyusiga modellarni qo'shish
    "search_model": ["products.Product", "orders.Order"],

    # Yuqori menyudagi tezkor havolalar (Top Menu)
    "topmenu_links": [
        {"name": "Bosh sahifa", "url": "admin:index", "permissions": ["auth.view_user"]},
        {"name": "Saytga o'tish", "url": "/", "new_window": True},
    ],

    # Yon panel sozlamalari (Sidebar)
    "show_sidebar": True,
    "navigation_expanded": True,
    "hide_apps": [],
    "hide_models": [],

    # Ilovalar va modellar uchun ikonkalar (FontAwesome)
    "icons": {
        "auth": "fas fa-users-cog",
        "auth.user": "fas fa-user",
        "auth.Group": "fas fa-users",
        "products.Product": "fas fa-box-open",
        "products.Category": "fas fa-list",
        "orders.Order": "fas fa-shopping-cart",
        "orders.OrderItem": "fas fa-boxes",
    },
    
    # Modellarning tartibi
    "order_with_respect_to": ["products", "orders", "auth"],

    # UI Theme sozlagichini ko'rsatish (Dizaynni jonli o'zgartirish uchun)
    "show_ui_builder": True,
}

# JAZZMIN DIZAYN TEMASI (UI TWEAKS)
JAZZMIN_UI_TWEAKS = {
    "navbar": "navbar-dark bg-primary",
    "theme": "flatly",  # Mavjud temalar: flatly, darkly, cerulean, cosmo, simplex va b.
    "sidebar": "sidebar-dark-primary",
    "accent": "accent-primary",
    "button_classes": {
        "primary": "btn-primary",
        "secondary": "btn-secondary",
        "info": "btn-info",
        "warning": "btn-warning",
        "danger": "btn-danger",
        "success": "btn-success"
    }
}