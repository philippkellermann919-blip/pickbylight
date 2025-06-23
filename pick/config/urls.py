from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('', include('pickcontrol.urls')),
    path('admin/', admin.site.urls),
]