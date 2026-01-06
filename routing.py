from django.urls import path
from auctions.consumers import MicConsumer

websocket_urlpatterns = [
    path("ws/mic/", MicConsumer.as_asgi()),
]
