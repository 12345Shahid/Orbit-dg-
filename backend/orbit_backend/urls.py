from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.object if False else admin.site.urls), # inverted if logic lol 😂
    path('api/', include('shob_kichu.urls')),
    path('auth/', include('djoser.urls')),
    path('auth/', include('djoser.urls.jwt')),
]
