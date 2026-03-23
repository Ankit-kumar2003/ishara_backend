from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.http import JsonResponse


def health_check(request):
    """Simple health check endpoint for Railway/Render uptime monitoring."""
    return JsonResponse({"status": "ok", "service": "Ishara Rashmi Portfolio API"})


urlpatterns = [
    # Admin
    path('admin/', admin.site.urls),

    # Health check
    path('', health_check),
    path('health/', health_check),

    # API v1
    path('api/portfolio/',     include('portfolio.urls')),
    path('api/contact/',       include('contact.urls')),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
