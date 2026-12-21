import os
from pathlib import Path
from dotenv import load_dotenv
load_dotenv()
BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = os.getenv("SECRET_KEY", "unsafe-dev-key-change-me")
DEBUG = os.getenv("DEBUG", "True").lower() == "true"
ALLOWED_HOSTS = os.getenv("ALLOWED_HOSTS", "localhost,127.0.0.1").split(",")
INSTALLED_APPS = [
 "django.contrib.admin","django.contrib.auth","django.contrib.contenttypes",
 "django.contrib.sessions","django.contrib.messages","django.contrib.staticfiles",
 "rest_framework","rest_framework_simplejwt","django_filters","drf_spectacular",
 "core","accounts","students","teachers","groups_app","attendance","payments",
 "homework","notifications","dashboard","reports",
]
MIDDLEWARE = [
 "django.middleware.security.SecurityMiddleware","django.contrib.sessions.middleware.SessionMiddleware",
 "django.middleware.common.CommonMiddleware","django.middleware.csrf.CsrfViewMiddleware",
 "django.contrib.auth.middleware.AuthenticationMiddleware","django.contrib.messages.middleware.MessageMiddleware",
 "django.middleware.clickjacking.XFrameOptionsMiddleware",
]
ROOT_URLCONF = "config.urls"
TEMPLATES = [{"BACKEND":"django.template.backends.django.DjangoTemplates","DIRS":[BASE_DIR/"templates"],
 "APP_DIRS":True,"OPTIONS":{"context_processors":["django.template.context_processors.request",
 "django.contrib.auth.context_processors.auth","django.contrib.messages.context_processors.messages"]}}]
WSGI_APPLICATION = "config.wsgi.application"
DATABASES = {"default":{"ENGINE":"django.db.backends.postgresql","NAME":os.getenv("DB_NAME","english_pro"),
 "USER":os.getenv("DB_USER","postgres"),"PASSWORD":os.getenv("DB_PASSWORD","postgres"),
 "HOST":os.getenv("DB_HOST","localhost"),"PORT":os.getenv("DB_PORT","5432")}}
AUTH_USER_MODEL = "accounts.User"
REST_FRAMEWORK = {"DEFAULT_AUTHENTICATION_CLASSES":["rest_framework_simplejwt.authentication.JWTAuthentication"],
 "DEFAULT_PERMISSION_CLASSES":["rest_framework.permissions.IsAuthenticated"],
 "DEFAULT_SCHEMA_CLASS":"drf_spectacular.openapi.AutoSchema","DEFAULT_FILTER_BACKENDS":["django_filters.rest_framework.DjangoFilterBackend",
 "rest_framework.filters.SearchFilter","rest_framework.filters.OrderingFilter"],
 "DEFAULT_PAGINATION_CLASS":"rest_framework.pagination.PageNumberPagination","PAGE_SIZE":20}
SPECTACULAR_SETTINGS = {"TITLE":"ENGLISH PRO API","DESCRIPTION":"O‘quv markazini boshqarish API","VERSION":"1.0.0"}
LANGUAGE_CODE="uz"
TIME_ZONE="Asia/Tashkent"
USE_I18N=True
USE_TZ=True
STATIC_URL="static/"
STATICFILES_DIRS=[BASE_DIR/"static"]
MEDIA_URL="media/"
MEDIA_ROOT=BASE_DIR/"media"
DEFAULT_AUTO_FIELD="django.db.models.BigAutoField"
