
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('django-admin/', admin.site.urls),
    path('', include('accounts.urls')),
    path('', include('dreams.urls')),
]


# CUSTOM ERROR HANDLERS
handler404 = 'config.views.custom_404'
handler500 = 'config.views.custom_500'
