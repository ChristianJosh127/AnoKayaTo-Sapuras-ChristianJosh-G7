
from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    path('django-admin/', admin.site.urls),

    # Redirect the main website URL to the login page
    path('', RedirectView.as_view(url='/login/', permanent=False), name='home'),

    path('', include('accounts.urls')),
    path('', include('dreams.urls')),
]


# CUSTOM ERROR HANDLERS
handler404 = 'config.views.custom_404'
handler500 = 'config.views.custom_500'
