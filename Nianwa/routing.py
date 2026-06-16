from django.urls import re_path
from . import consumers

# Routes WebSocket de l'app Nianwa
websocket_urlpatterns = [
    # ws://host/ws/capteurs/  ← point de connexion de l'ESP32 ET du dashboard
    re_path(r'ws/capteurs/$', consumers.CapteurConsumer.as_asgi()),
]
