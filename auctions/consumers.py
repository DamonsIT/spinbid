import json
from channels.generic.websocket import AsyncWebsocketConsumer

class MicConsumer(AsyncWebsocketConsumer):
    # Store all connected clients
    clients = {}

    async def connect(self):
        # Unique ID for this WebSocket connection
        self.client_id = self.channel_name

        # Register client
        MicConsumer.clients[self.client_id] = self

        await self.accept()

    async def disconnect(self, close_code):
        # Remove client on disconnect
        if self.client_id in MicConsumer.clients:
            del MicConsumer.clients[self.client_id]

    async def receive(self, text_data):
        """
        This relays WebRTC signaling messages between:
        - Host (mic broadcaster)
        - All viewers (mic receivers)
        """

        data = json.loads(text_data)

        # Relay signaling to all other clients
        for cid, client in MicConsumer.clients.items():
            if cid != self.client_id:
                await client.send(text_data=json.dumps(data))
