#!/bin/bash

# IoT Sensor System - Quick Start Script

echo "🚀 Starting IoT Sensor Management System..."
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found. Please run setup first:"
    echo "   python3 -m venv venv"
    echo "   source venv/bin/activate"
    echo "   pip install -r requirements.txt"
    exit 1
fi

# Activate virtual environment
source venv/bin/activate

# Check Redis
echo "🔍 Checking Redis..."
if ! systemctl is-active --quiet redis-server; then
    echo "⚠️  Redis is not running. Starting Redis..."
    sudo systemctl start redis-server
fi

# Check Mosquitto
echo "🔍 Checking Mosquitto MQTT Broker..."
if ! systemctl is-active --quiet mosquitto; then
    echo "⚠️  Mosquitto is not running. Starting Mosquitto..."
    sudo systemctl start mosquitto
fi

echo ""
echo "✅ Services are ready!"
echo ""
echo "📋 To run the application, you need 2 terminals:"
echo ""
echo "Terminal 1 - MQTT Consumer:"
echo "  cd /home/jesselee/gestion_grandeurs"
echo "  source venv/bin/activate"
echo "  mqttasgi --host localhost --port 1883 gestion_grandeurs.asgi:application"
echo ""
echo "Terminal 2 - Django ASGI Server:"
echo "  cd /home/jesselee/gestion_grandeurs"
echo "  source venv/bin/activate"
echo "  daphne -b 0.0.0.0 -p 8000 gestion_grandeurs.asgi:application"
echo ""
echo "Then access: http://localhost:8000/dashboard/"
echo ""
echo "To test, publish MQTT messages:"
echo "  mosquitto_pub -h localhost -t sensor/temperature -m '{\"val\":25.0,\"dep\":\"lab1\"}'"
echo ""
