"""
Root URL map. Owner: Member 1.

 /api/register/
 /api/login/
 /api/token/refresh/
 /api/me/
    -> accounts/urls.py

 /api/tasks/
 /api/tasks/<id>/
    -> tasks/urls.py
"""

from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    # Django Admin
    path('admin/', admin.site.urls),

    # Accounts API: Register, Login, Token Refresh, and User Profile
    path('api/', include('accounts.urls')),

    # Tasks API: Task CRUD
    path('api/', include('tasks.urls')),
]
