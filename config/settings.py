"""
Django settings for config project.
Utilise django-environ pour charger les variables depuis le fichier .env
"""

from pathlib import Path
import os
import environ # Importation de la bibliothèque

# Initialiser django-environ
env = environ.Env(
    # Définition des types de variables par défaut (si non trouvées dans .env)
    DEBUG=(bool, False) 
)

BASE_DIR = Path(__file__).resolve().parent.parent

# Lecture du fichier .env
environ.Env.read_env(os.path.join(BASE_DIR, '.env'))


# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent


# Quick-start development settings - unsuitable for production
# Les variables sont lues directement depuis le fichier .env
SECRET_KEY = env('SECRET_KEY')

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = env('DEBUG')

# Conversion de la chaîne ALLOWED_HOSTS en liste
ALLOWED_HOSTS = env.list('ALLOWED_HOSTS', default=['127.0.0.1'])


# --------------------------------------------------------------------------
## APPLICATION DEFINITION
# --------------------------------------------------------------------------

INSTALLED_APPS = [
    # Django Contrib Apps
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Third-party Apps
    'rest_framework', 
    'corsheaders', # Activation de CORS pour le frontend
    'django_filters', # Pour le filtrage avancé dans DRF
    'django_extensions', # Outils supplémentaires pour le développement
    'rest_framework_swagger', # Documentation API Swagger
    'drf_spectacular', # Alternative Swagger/OpenAPI
    'drf_spectacular_sidecar', # Fichiers statiques pour Spectacular

    # Local Apps (Vos 6 applications)
    'core',
    'academics',
    'students',
    'teaching',
    'evaluation',
    'finance',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'corsheaders.middleware.CorsMiddleware', # Middleware CORS doit être ici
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


# --------------------------------------------------------------------------
## DATABASE (PostgreSQL)
# --------------------------------------------------------------------------

# Lit la variable DATABASE_URL du .env et la configure automatiquement
DATABASES = {
    'default': env.db(),
}


# --------------------------------------------------------------------------
## CUSTOM USER MODEL
# --------------------------------------------------------------------------

AUTH_USER_MODEL = 'core.User' 

# --------------------------------------------------------------------------
## DRF & CORS
# --------------------------------------------------------------------------

REST_FRAMEWORK = {
    'DEFAULT_RENDERER_CLASSES': [
        'rest_framework.renderers.JSONRenderer',
    ],
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.SessionAuthentication', 
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticated',
    ],
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 25,
'DEFAULT_SCHEMA_CLASS': 'drf_spectacular.openapi.AutoSchema',
}

# Configuration CORS pour le frontend React/Next.js
CORS_ALLOWED_ORIGINS = env.list('CORS_ALLOWED_HOSTS', default=[])
CORS_ALLOW_CREDENTIALS = True # Important si vous utilisez des sessions/cookies



SPECTACULAR_SETTINGS = {
    'SWAGGER_UI_DIST': 'SIDECAR',  # shorthand to use the sidecar instead
    'SWAGGER_UI_FAVICON_HREF': 'SIDECAR',
    'REDOC_DIST': 'SIDECAR',
    # OTHER SETTINGS
}
# --------------------------------------------------------------------------
## INTERNATIONALIZATION (i18n)
# --------------------------------------------------------------------------

LANGUAGE_CODE = 'fr-fr'
TIME_ZONE = 'Africa/Lubumbashi' # Exemple
USE_I18N = True
USE_TZ = True


# --------------------------------------------------------------------------
## STATIC & MEDIA FILES
# --------------------------------------------------------------------------

STATIC_URL = '/static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles') 
STATICFILES_DIRS = [
    os.path.join(BASE_DIR, "static"),
]

MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

# --------------------------------------------------------------------------
## DJANGO-EXTENSIONS CONFIG
# --------------------------------------------------------------------------

# AJOUT CRUCIAL : Définit les chemins où 'runscript' doit chercher les scripts.
# Nous utilisons 'BASE_DIR / "config" / "scripts"' qui pointe vers 
# C:\Users\Dev\Desktop\BUSINESS\LAPROMESSE\sms\config\scripts
RUNSCRIPT_DIRS = [
    BASE_DIR / "config" / "scripts",
]


# --------------------------------------------------------------------------
## DEFAULT CONFIG
# --------------------------------------------------------------------------

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'