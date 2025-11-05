"""
MQTT Consumer for handling sensor data from MQTT broker.
Receives temperature data and broadcasts to WebSocket clients via channel layer.
"""

from mqttasgi.consumers import MqttConsumer
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync
import json


class GrandeurMqttConsumer(MqttConsumer):
    """
    Consumer that subscribes to MQTT topics and forwards messages 
    to channel layer groups for WebSocket broadcasting.
    """
    
    async def connect(self):
        """
        Called when MQTT connection is established.
        Subscribe to sensor/temperature topic.
        """
        await self.subscribe('sensor/temperature', 2)  # QoS 2
        print('[MQTT] Connected and subscribed to sensor/temperature')
        
    async def receive(self, mqtt_message):
        """
        Called when an MQTT message is received.
        Forwards the message to the channel layer group.
        
        Args:
            mqtt_message: Dictionary containing 'topic' and 'payload'
        """
        topic = mqtt_message.get('topic', '')
        payload = mqtt_message.get('payload', b'').decode('utf-8')
        
        print(f'[MQTT] Received message on topic: {topic}')
        print(f'[MQTT] Payload: {payload}')
        
        # Send to channel layer group for WebSocket consumers
        channel_layer = get_channel_layer()
        await channel_layer.group_send(
            'sensor_temperature',
            {
                'type': 'sensor.temperature',
                'payload': payload,
                'topic': topic
            }
        )
        
        # Also trigger persistence
        await self.sensor_temperature({'payload': payload, 'topic': topic})
        
    async def sensor_temperature(self, event):
        """
        Handler for sensor temperature events.
        This is called when messages are sent to the group.
        Handles persistence to Firebase.
        
        Args:
            event: Dictionary containing 'payload' and 'topic'
        """
        payload = event['payload']
        print(f'[MQTT] Processing sensor temperature: {payload}')
        
        # Import and call persistence
        try:
            from persistence.persistence_engine import persist_data
            await persist_data(payload)
        except Exception as e:
            print(f'[MQTT] Error persisting data: {e}')
        
    async def disconnect(self):
        """
        Called when MQTT connection is closed.
        Unsubscribe from topics.
        """
        await self.unsubscribe('sensor/temperature')
        print('[MQTT] Disconnected and unsubscribed from sensor/temperature')
