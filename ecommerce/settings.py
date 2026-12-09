from pathlib import Path
import os

# Finds the main project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Keeps the secret key private
# The backup key is only for development
SECRET_KEY = os.environ.get(
    'DJANGO_SECRET_KEY',
    'django-insecure-local-development-only'
)

# Shows errors while working on the website
DEBUG = True

# Controls which hosts can access the website
ALLOWED_HOSTS = []

# All the apps used in my project
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'shop',
    'cart',
    'orders',
]

# Helps Django handle requests, security, and sessions
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

# Connects to the main URL file
ROOT_URLCONF = "ecommerce.urls"

# Tells Django where to find my HTML files
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        'DIRS': [BASE_DIR / 'templates'],
        "APP_DIRS": True,
        "OPTIONS": {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',

                # Makes the shopping cart available on every template
                'cart.context_processors.cart',
            ],
        },
    },
]

# Helps Django run the website on a server
WSGI_APPLICATION = "ecommerce.wsgi.application"

# Uses SQLite to store my website information
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

# Makes sure passwords meet the requirements
AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]

# Language and time settings
LANGUAGE_CODE = "en-us"

TIME_ZONE = "UTC"

USE_I18N = True

USE_TZ = True

# Location for CSS and JavaScript files
STATIC_URL = "static/"

# Tells Django where to find our static files
STATICFILES_DIRS = [BASE_DIR / 'static']

# Sets the default type for database IDs
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# Stores and displays my clothing pictures
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# Keeps track of the shopping cart in the session
CART_SESSION_ID = 'cart'

# Allows requests from my development website
CSRF_TRUSTED_ORIGINS = [
    'https://localhost:8000',
]