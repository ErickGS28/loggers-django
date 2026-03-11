from pathlib import Path
import logging
from loguru import logger
from backend.interceptor import InterceptorHandler

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent


# Quick-start development settings - unsuitable for production
# See https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'django-insecure-3isihr&e^nr*j7_+i524m8ij%=h+dyr7i-=qqw4ec$#(05@z+d'

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

ALLOWED_HOSTS = []


# Application definition

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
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

ROOT_URLCONF = 'backend.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'backend.wsgi.application'


# Database
# https://docs.djangoproject.com/en/5.2/ref/settings/#databases

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


# Password validation
# https://docs.djangoproject.com/en/5.2/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Internationalization
# https://docs.djangoproject.com/en/5.2/topics/i18n/

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'UTC'

USE_I18N = True

USE_TZ = True


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/5.2/howto/static-files/

STATIC_URL = 'static/'

# Default primary key field type
# https://docs.djangoproject.com/en/5.2/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

LOGS_DIR = BASE_DIR.parent / 'logs'
LOGS_DIR.mkdir(exist_ok=True)

logging.basicConfig(handlers=[InterceptorHandler()], level=0, force=True)

logger.add(LOGS_DIR / 'app.log', rotation='10 MB', retention='7 days', level='DEBUG')



LOGGING_CONFIG = None
LOGURU_LOGGINGS = {
    "handlers": [ {
        "sink": BASE_DIR / "logs/debug.log",
        "level": "DEBUG",
        "filter": lambda record: record["level"].no <= logger.level("DEBUG").no, # No se configura cn 10, 15 etc a mano.
        "format": ("{time:YYYY-MM-DD HH:mm:ss} | {level:<8} | {name}: (function: {function}, line: {line}) - {message}"),
        "rotation": "10 MB", # permite que despues de tanto peso el archivo cambie. En este caso si pesa 10 mb habrá uno nuevo.
        "retention": "7 days", # permite que despues de tanto tiempo el archivo cambie. En este caso si pasa 7 días habrá uno nuevo.
        "compression": "zip", # permite que el archivo se comprima. En este caso se comprimirá en zip.
    },
{
        "sink": BASE_DIR / "logs/error.log",
        "level": "ERROR",
        "filter": lambda record: record["level"].no >= logger.level("ERROR").no, # No se configura cn 10, 15 etc a mano.
        "format": ("{time:YYYY-MM-DD HH:mm:ss} | {level:<8} | {name}: (function: {function}, line: {line}) - {message}"),
        "rotation": "10 MB", # permite que despues de tanto peso el archivo cambie. En este caso si pesa 10 mb habrá uno nuevo.
        "retention": "7 days", # permite que despues de tanto tiempo el archivo cambie. En este caso si pasa 7 días habrá uno nuevo.
        "compression": "zip", # permite que el archivo se comprima. En este caso se comprimirá en zip.
        "backtrace": True, # permite que se muestre el backtrace en caso de error.
        "diagnose": True, # permite que se muestre el diagnose en caso de error.
    },
{
        "sink": BASE_DIR / "logs/warning.log",
        "level": "WARNING",
        "filter": lambda record: record["level"].no == logger.level("WARNING").no, # No se configura cn 10, 15 etc a mano.
        "format": ("{time:YYYY-MM-DD HH:mm:ss} | {level:<8} | {name}: (function: {function}, line: {line}) - {message}"),
        "rotation": "10 MB", # permite que despues de tanto peso el archivo cambie. En este caso si pesa 10 mb habrá uno nuevo.
        "retention": "7 days", # permite que despues de tanto tiempo el archivo cambie. En este caso si pasa 7 días habrá uno nuevo.
        "compression": "zip", # permite que el archivo se comprima. En este caso se comprimirá en zip.
    },
{
        "sink": BASE_DIR / "logs/info.log",
        "level": "INFO",
        "filter": lambda record: record["level"].no <= logger.level("INFO").no, # No se configura cn 10, 15 etc a mano.
        "format": ("{time:YYYY-MM-DD HH:mm:ss} | {level:<8} | {name}: (function: {function}, line: {line}) - {message}"),
        "rotation": "10 MB", # permite que despues de tanto peso el archivo cambie. En este caso si pesa 10 mb habrá uno nuevo.
        "retention": "7 days", # permite que despues de tanto tiempo el archivo cambie. En este caso si pasa 7 días habrá uno nuevo.
        "compression": "zip", # permite que el archivo se comprima. En este caso se comprimirá en zip.
        "backtrace": True, # permite que se muestre el backtrace en caso de error.
        "diagnose": True, # permite que se muestre el diagnose en caso de error.
    },
                 ]
}

logger.configure(**LOGURU_LOGGINGS)

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {"loguru": {"class": "backend.interceptor.InterceptorHandler"}},
    "root": {"handlers": ["loguru"], "level": "DEBUG"},        
}

# Esto significa que se deshabilitan los loggers existentes, 
# se agrega un nuevo handler llamado "loguru" que utiliza la clase 
# InterceptorHandler definida en este archivo, y se establece que el logger raíz (root) utilice este handler
# con un nivel de log de DEBUG. Esto permite que todos 
# los logs generados por Django sean interceptados y 
# manejados por Loguru a través del InterceptorHandler.
