import os
import pathlib
from django.utils.translation import gettext_lazy as _lazy

# Базовая директория проекта
BASE_DIR = pathlib.Path(__file__).resolve().parent.parent.parent

# Секретный ключ
SECRET_KEY = "django-insecure-c=p#v5ei309sj$h)!s!&9&se+p$^nqz^4^hk5ff=ygft+)e5oj"

DEBUG = True

ALLOWED_HOSTS = ["localhost", "127.0.0.1"]

# region SECURITY
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
CSRF_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = "Lax"
SESSION_COOKIE_AGE = 60 * 60 * 24  # 1 день
SESSION_SAVE_EVERY_REQUEST = True  # Продлевать сессию при активности

# Безопасные заголовки
SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_BROWSER_XSS_FILTER = True
X_FRAME_OPTIONS = "DENY"
# endregion

WSGI_APPLICATION = "core.wsgi.application"
ASGI_APPLICATION = "core.asgi.application"
ROOT_URLCONF = "urls"

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "django.contrib.sitemaps",
    "rest_framework",
    "core",
    "core.modules.user",
    "spirit_fitness",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "django.middleware.locale.LocaleMiddleware",
]

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

DATA_UPLOAD_MAX_NUMBER_FIELDS = 10240

# region AUTH
AUTH_USER_MODEL = "core_user.User"
AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
        "OPTIONS": {"min_length": 6},
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]
# endregion

# region STATICFILES
STATIC_ROOT = os.path.join(BASE_DIR, "static")
STATIC_URL = "/static/"
# endregion

# region MEDIAFILES
MEDIA_ROOT = os.path.join(BASE_DIR, "media")
MEDIA_URL = "/media/"
# endregion

# region DATABASE
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": "django-interview",
        "USER": "django-interviewer",
        "PASSWORD": "KE*x%}Nsypc79E",
        "HOST": "178.253.40.36",
        "PORT": "5432",
    },
}
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
# endregion

# region STORAGES
STORAGES = {
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
    },
    "staticfiles": {
        "BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage",
    },
}
# endregion

# region I18N
LANGUAGE_CODE = "ru"
TIME_ZONE = "Europe/Moscow"
USE_I18N = True
USE_L10N = True
USE_TZ = True

LANGUAGES = (("ru", _lazy("Русский")),)
LOCALE_PATHS = (BASE_DIR / "locales",)
# endregion

# region CACHE
CACHE_TIMEOUT = 60 * 60 * 2  # два часа
# endregion

# region DRF
REST_FRAMEWORK = {
    "DEFAULT_PERMISSION_CLASSES": ("rest_framework.permissions.AllowAny",),
    "PAGE_SIZE": 500,
    "DEFAULT_PAGINATION_CLASS": "core.restframework.pagination.LimitOffsetPagination",
    "DEFAULT_FILTER_BACKENDS": ["django_filters.rest_framework.DjangoFilterBackend"],
    "DEFAULT_PARSER_CLASSES": [
        "rest_framework.parsers.JSONParser",
    ],
}
# endregion

# region SAFEDELETE
SAFE_DELETE_INTERPRET_UNDELETED_OBJECTS_AS_CREATED = True
# endregion
