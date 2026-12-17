"""


Root URL map. Owner: Member 1.
/api/register/, /api/login/, /api/token/refresh/, /api/me/   -> accounts/urls.py
/api/tasks/ and /api/tasks/<id>/                              -> tasks/urls.py
"""
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('accounts.urls')),
    path('api/', include('tasks.urls')),
]