from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from resumes import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.resume_list, name='resume_list'),
    path('upload/', views.resume_upload, name='resume_upload'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)