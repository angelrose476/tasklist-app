
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    # Homepage
    path('admin/', admin.site.urls),
    path('api/auth/', include('accounts.urls')),
    path('auth/', include('accounts.urls')),
    path('api/accounts/', include('accounts.urls')),
    path('api/', include('tasks.urls')),
]
