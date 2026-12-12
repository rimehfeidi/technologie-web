from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Page d'accueil : redirection vers la liste des rendez-vous
    path('', RedirectView.as_view(pattern_name='Appointement:appointment_list', permanent=False)),
    path('admin/', admin.site.urls),
    path('appointement/', include('Appointement.urls')),
    path('account/', include('Account.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
