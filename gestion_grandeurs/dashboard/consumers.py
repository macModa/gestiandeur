"""
WebSocket Consumer for Dashboard.
Handles real-time communication with web clients.
"""

from channels.generic.websocket import AsyncWebsocketConsumer
import json


class DashboardConsumer(AsyncWebsocketConsumer):
    """
    WebSocket consumer that receives sensor data from channel layer 
    and sends it to connected web clients.
    """
    
    async def connect(self):
        """
        Called when WebSocket connection is established.
        Accept the connection and add to sensor_temperature group.
        """
        await self.accept()
        
        # Add this connection to the sensor_temperature group
        self.group_name = 'sensor_temperature'
        await self.channel_layer.group_add(
            self.group_name,
            self.channel_name
        )
        
        # Send initial connection message
        await self.send(text_data=json.dumps({
            'type': 'connection',
            'message': 'Connected to sensor temperature stream'
        }))
        
        print(f'[WebSocket] Client connected: {self.channel_name}')
    
    async def disconnect(self, close_code):
        """
        Called when WebSocket connection is closed.
        Remove from group.
        """
        await self.channel_layer.group_discard(
            self.group_name,
            self.channel_name
        )
        print(f'[WebSocket] Client disconnected: {self.channel_name}')
    
    async def receive(self, text_data):
        """
        Called when client sends data to server.
        Currently not used but can be extended.
        """
        print(f'[WebSocket] Received from client: {text_data}')
    
    async def sensor_temperature(self, event):
        """
        Handler for sensor.temperature events from channel layer.
        Forwards the data to WebSocket client.
        
        Args:
            event: Dictionary containing 'payload' and 'topic'
        """
        payload = event['payload']
        topic = event.get('topic', 'sensor/temperature')
        
        print(f'[WebSocket] Sending to client: {payload}')
        
        # Send to WebSocket
        await self.send(text_data=json.dumps({
            'type': 'sensor_data',
            'topic': topic,
            'data': payload
        }))
