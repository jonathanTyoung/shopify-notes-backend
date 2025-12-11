from django.contrib import admin
from django.urls import path
from core import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("auth/install/", views.auth_install),
    path("auth/callback/", views.auth_callback),
    path("api/hello/", views.hello),
]
