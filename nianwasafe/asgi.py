"""
ASGI config for nianwasafe — avec Django Channels pour WebSocket ESP32.
"""
import os

from django.core.asgi import get_asgi_application
from channels.routing import ProtocolTypeRouter, URLRouter
from channels.auth import AuthMiddlewareStack

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'nianwasafe.settings')

# Import des routes WebSocket de l'app Nianwa
from Nianwa.routing import websocket_urlpatterns  # noqa: E402

application = ProtocolTypeRouter({
    # Requêtes HTTP classiques → Django
    "http": get_asgi_application(),

    # Connexions WebSocket → Channels
    # AuthMiddlewareStack permet d'accéder à request.user dans les consumers
    "websocket": AuthMiddlewareStack(
        URLRouter(websocket_urlpatterns)
    ),
})
