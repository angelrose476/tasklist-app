from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Django Admin
    path("admin/", admin.site.urls),
    # Accounts API: Register, Login, JWT Refresh, Current User
    path("api/", include("accounts.urls")),
    # Tasks API: List, Create, Update, Delete, Retrieve
    path("api/", include("tasks.urls")),
]
