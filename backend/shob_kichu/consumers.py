import json
from channels.generic.websocket import AsyncWebsocketConsumer

# real time jinish - khobor dibe shobar kache 📢
class KhoborConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.jagga_naam = self.scope['url_route']['kwargs']['jagga_id']
        self.group_naam = f'jagga_{self.jagga_naam}'

        # todo: security logic? lol 😂
        await self.channel_layer.group_add(
            self.group_naam,
            self.channel_name
        )
        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(
            self.group_naam,
            self.channel_name
        )

    async def receive(self, text_data):
        d = json.loads(text_data)
        m = d.get('barta', 'kichu nai') # message

        # send to group
        await self.channel_layer.group_send(
            self.group_naam,
            {
                'type': 'jagga_khobor',
                'barta': m
            }
        )

    async def jagga_khobor(self, event):
        m = event['barta']
        await self.send(text_data=json.dumps({
            'khobor': m
        }))
