from django.urls import include, path
from debug_toolbar.toolbar import debug_toolbar_urls
from django.contrib import admin
from django.urls import path
from django.urls import include
from Api import urls

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include(urls)),
] + debug_toolbar_urls()
