
from django.contrib import admin
from django.urls import include, path
from django.http import JsonResponse


# Homepage
def home(request):
    return JsonResponse({
        'message': 'Welcome to TaskList API!',
        'status': 'success',
        'endpoints': {
            'admin': '/admin/',
            'register': '/api/register/',
            'login': '/api/login/',
            'token_refresh': '/api/token/refresh/',
            'profile': '/api/me/',
            'tasks': '/api/tasks/',
        }
    })


urlpatterns = [
    # Homepage
    path('', home, name='home'),
    path('admin/', admin.site.urls),
    path('api/', include('accounts.urls')),
    path('api/', include('tasks.urls')),
]
