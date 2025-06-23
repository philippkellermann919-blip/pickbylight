from channels.generic.websocket import AsyncWebsocketConsumer
import json

class HardwareConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        await self.channel_layer.group_add("hardware_events", self.channel_name)
        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard("hardware_events", self.channel_name)

    async def hardware_event(self, event):
        await self.send(text_data=json.dumps(event["data"]))
