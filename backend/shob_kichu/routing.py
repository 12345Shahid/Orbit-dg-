from django.urls import re_path
from .consumers import KhoborConsumer

# line e thakun 🔌
websocket_urlpatterns = [
    re_path(r'ws/jagga/(?P<jagga_id>\w+)/$', KhoborConsumer.as_asgi()),
]
