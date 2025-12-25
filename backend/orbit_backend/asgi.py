import os
from django.core.asgi import get_asgi_application
from channels.routing import ProtocolTypeRouter, URLRouter
from channels.auth import AuthMiddlewareStack
import shob_kichu.routing

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'orbit_backend.settings')

# asgi connection 🚄
application = ProtocolTypeRouter({
    "http": get_asgi_application(),
    "websocket": AuthMiddlewareStack(
        URLRouter(
            shob_kichu.routing.websocket_urlpatterns
        )
    ),
})
