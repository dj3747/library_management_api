from django.urls import path, include, re_path
from django.contrib import admin
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from django.conf.urls.static import static

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from config import settings

# Создаем схему документации
schema_view = get_schema_view(
    openapi.Info(
        title="Book Library API",
        default_version="v1",
        description="API для работы с книгами и пользователями",
        terms_of_service="https://www.google.com/policies/terms/",
        contact=openapi.Contact(email="contact@booklibrary.local"),
        license=openapi.License(name="BSD License"),
    ),
    public=True,
    permission_classes=[permissions.AllowAny],
)

# Настроенные URL-ы
urlpatterns = [
    path("admin/", admin.site.urls),
    # URL-адреса для получения и обновления JWT-токенов
    path("api/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    # URL-адреса для Swagger UI
    re_path(
        r"^swagger(?P<format>\.json|\.yaml)$",
        schema_view.without_ui(cache_timeout=0),
        name="schema-json",
    ),
    re_path(
        r"^swagger/$",
        schema_view.with_ui("swagger", cache_timeout=0),
        name="schema-swagger-ui",
    ),
    re_path(
        r"^redoc/$", schema_view.with_ui("redoc", cache_timeout=0), name="schema-redoc"
    ),
    # Ваши другие URL-адреса API
    path("api/users/", include("users.urls")),
    path("api/catalog/", include("catalog.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
