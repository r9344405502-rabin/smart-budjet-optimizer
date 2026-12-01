from django.contrib import admin
from django.contrib.staticfiles.views import serve
from django.urls import path, include, re_path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('finance.urls')),
    re_path(r'^static/(?P<path>.*)$', serve, {'insecure': True}),
]
