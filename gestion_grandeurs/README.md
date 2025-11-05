# IoT Sensor Management System (Gestion Grandeurs)

A complete Django-based IoT system for real-time sensor data management using MQTT, WebSockets, Redis, and Firebase.

## 🏗️ Architecture

```
┌─────────────┐
│   MQTT      │ (Mosquitto Broker)
│   Sensors   │
└──────┬──────┘
       │ MQTT Messages
       ↓
┌─────────────────────────────────────────┐
│         Django ASGI Application         │
│  ┌─────────────────────────────────┐   │
│  │   GrandeurMqttConsumer          │   │
│  │   (subscribes to sensor/temp)   │   │
│  └──────────────┬──────────────────┘   │
│                 ↓                       │
│  ┌─────────────────────────────────┐   │
│  │   Redis Channel Layer           │   │
│  │   (Group: sensor_temperature)   │   │
│  └──────────────┬──────────────────┘   │
│                 ↓                       │
│  ┌─────────────────────────────────┐   │
│  │   DashboardConsumer             │   │
│  │   (WebSocket)                   │   │
│  └──────────────┬──────────────────┘   │
│                 │                       │
│  ┌──────────────┴──────────────────┐   │
│  │   Persistence Engine            │   │
│  │   (Firebase RT DB & Firestore)  │   │
│  └─────────────────────────────────┘   │
└─────────────────────────────────────────┘
       │ WebSocket
       ↓
┌─────────────┐
│  Dashboard  │ (Web Browser)
│  (HTML/JS)  │
└─────────────┘
```

## 🚀 Features

- ✅ **MQTT Integration**: Subscribe to sensor topics via Mosquitto broker
- ✅ **Real-time WebSocket**: Live dashboard updates using Django Channels
- ✅ **Redis Channel Layer**: Efficient message broadcasting between MQTT and WebSocket
- ✅ **Firebase Persistence**: Dual storage with Realtime Database and Firestore
- ✅ **ASGI Architecture**: Fully asynchronous Django application
- ✅ **Modern Dashboard**: Beautiful, responsive UI with real-time sensor visualization
- ✅ **REST API**: RESTful endpoints for sensor data retrieval

## 📋 Prerequisites

### System Requirements
- **OS**: Linux (Ubuntu/Debian recommended)
- **Python**: 3.8+
- **Redis**: 6.0+
- **Mosquitto**: 2.0+

### Install System Dependencies

```bash
# Update package lists
sudo apt-get update

# Install Redis
sudo apt install redis
redis-cli --version

# Start Redis
sudo systemctl start redis-server
sudo systemctl enable redis-server
sudo systemctl status redis-server

# Install Mosquitto MQTT Broker
sudo apt install -y mosquitto

# Install Mosquitto Client Tools
sudo apt install -y mosquitto-clients

# Start Mosquitto
sudo systemctl start mosquitto
sudo systemctl enable mosquitto
sudo systemctl status mosquitto
```

## 🛠️ Installation

### 1. Clone/Navigate to Project

```bash
cd /home/jesselee/gestion_grandeurs
```

### 2. Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Firebase (Optional but Recommended)

#### Get Firebase Credentials:

1. Go to [Firebase Console](https://console.firebase.google.com/)
2. Create a new project or select existing
3. Go to **Project Settings** → **Service Accounts**
4. Click **Generate New Private Key**
5. Save the JSON file as `persistence/firebase-credentials.json`

#### Update Firebase Config:

Edit `persistence/persistence_engine.py` and update the `firebase_config` dictionary:

```python
firebase_config = {
    "apiKey": "YOUR_API_KEY",
    "authDomain": "your-project.firebaseapp.com",
    "databaseURL": "https://your-project-default-rtdb.firebaseio.com",
    "projectId": "your-project-id",
    "storageBucket": "your-project.appspot.com",
    "messagingSenderId": "YOUR_SENDER_ID",
    "appId": "YOUR_APP_ID"
}
```

**Note**: The system will work without Firebase using mock persistence (prints to console).

### 5. Run Django Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create Superuser (Optional)

```bash
python manage.py createsuperuser
```

## 🎯 Running the Application

### Start All Services

You need to run **3 separate terminals**:

#### Terminal 1: MQTT Consumer (connects to MQTT broker)

```bash
cd /home/jesselee/gestion_grandeurs
source venv/bin/activate
mqttasgi --host localhost --port 1883 gestion_grandeurs.asgi:application
```

This connects to the Mosquitto MQTT broker and subscribes to `sensor/temperature`.

#### Terminal 2: Daphne ASGI Server (WebSocket + HTTP)

```bash
cd /home/jesselee/gestion_grandeurs
source venv/bin/activate
daphne -b 0.0.0.0 -p 8000 gestion_grandeurs.asgi:application
```

This serves the Django application with WebSocket support.

#### Terminal 3: Test MQTT Publisher (Simulate Sensor)

```bash
# Subscribe to see messages (optional)
mosquitto_sub -h localhost -t "sensor/temperature"

# Publish test data
mosquitto_pub -h localhost -t sensor/temperature -m '{"val":22.5,"dep":"dept1"}'
mosquitto_pub -h localhost -t sensor/temperature -m '{"val":23.0,"dep":"dept2"}'
mosquitto_pub -h localhost -t sensor/temperature -m '{"val":24.5,"dep":"dept1"}'
```

## 🌐 Access the Application

- **Home Page**: http://localhost:8000/
- **Dashboard**: http://localhost:8000/dashboard/
- **Admin Panel**: http://localhost:8000/admin/
- **API Health Check**: http://localhost:8000/api/health/
- **API Readings**: http://localhost:8000/api/readings/?limit=10

## 📊 Testing the System

### 1. Open Dashboard

Navigate to http://localhost:8000/dashboard/ in your web browser.

### 2. Publish MQTT Messages

In a terminal, run:

```bash
# Temperature in department 1
mosquitto_pub -h localhost -t sensor/temperature -m '{"val":25.3,"dep":"lab1"}'

# Temperature in department 2
mosquitto_pub -h localhost -t sensor/temperature -m '{"val":22.8,"dep":"lab2"}'

# Extreme temperature
mosquitto_pub -h localhost -t sensor/temperature -m '{"val":35.0,"dep":"server_room"}'
```

### 3. Observe Real-time Updates

You should see:
- ✅ Temperature value updates on the dashboard
- ✅ Department name changes
- ✅ Real-time log entries
- ✅ Console logs in Terminal 1 (MQTT Consumer)
- ✅ Console logs in Terminal 2 (Daphne Server)
- ✅ Data persisted to Firebase (if configured)

## 🗂️ Project Structure

```
gestion_grandeurs/
├── gestion_grandeurs/          # Main project configuration
│   ├── settings.py             # Django settings with ASGI & Channel Layers
│   ├── asgi.py                 # ASGI application (HTTP, MQTT, WebSocket)
│   ├── urls.py                 # Main URL routing
│   └── wsgi.py                 # WSGI (legacy, not used)
│
├── mqtt_topics/                # MQTT consumer app
│   ├── consumers.py            # GrandeurMqttConsumer
│   └── ...
│
├── dashboard/                  # WebSocket dashboard app
│   ├── consumers.py            # DashboardConsumer
│   ├── views.py                # Dashboard view
│   ├── urls.py                 # Dashboard URLs
│   ├── routing.py              # WebSocket URL patterns
│   └── templates/
│       └── dashboard/
│           └── dashboard.html  # Real-time dashboard UI
│
├── persistence/                # Firebase integration
│   ├── persistence_engine.py  # Firebase RT DB & Firestore
│   └── firebase-credentials.json.template
│
├── grandeurs/                  # Business logic models
│   ├── models.py               # Grandeur, Mesure models
│   └── admin.py                # Admin registration
│
├── website/                    # Public website
│   ├── views.py                # Home page
│   ├── urls.py
│   └── templates/
│       └── website/
│           └── home.html       # Landing page
│
├── webapi/                     # REST API
│   ├── views.py                # API endpoints
│   └── urls.py                 # API routing
│
├── manage.py                   # Django management script
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## 🔧 Configuration

### Redis Configuration

Default: `127.0.0.1:6379`

Edit in `settings.py`:

```python
CHANNEL_LAYERS = {
    "default": {
        "BACKEND": "channels_redis.core.RedisChannelLayer",
        "CONFIG": {
            "hosts": [("127.0.0.1", 6379)],
        },
    },
}
```

### MQTT Configuration

Default: `localhost:1883`

Change in the `mqttasgi` command:

```bash
mqttasgi --host YOUR_MQTT_BROKER --port 1883 gestion_grandeurs.asgi:application
```

## 🐛 Troubleshooting

### Redis Connection Error

```bash
# Check Redis status
sudo systemctl status redis-server

# Restart Redis
sudo systemctl restart redis-server

# Test Redis
redis-cli ping
# Should return: PONG
```

### Mosquitto Connection Error

```bash
# Check Mosquitto status
sudo systemctl status mosquitto

# Restart Mosquitto
sudo systemctl restart mosquitto

# Test MQTT
mosquitto_sub -h localhost -t test/topic
```

### WebSocket Not Connecting

1. Ensure Daphne is running on port 8000
2. Check browser console for errors
3. Verify ALLOWED_HOSTS in settings.py includes your hostname

### No Data Persisting to Firebase

1. Check `persistence/firebase-credentials.json` exists
2. Verify Firebase config in `persistence/persistence_engine.py`
3. Look for error messages in Terminal 1 (MQTT Consumer)

### MQTT Consumer Not Receiving Messages

1. Verify Mosquitto is running
2. Test with `mosquitto_sub` directly
3. Check the topic name matches: `sensor/temperature`
4. Ensure QoS is compatible (using QoS 2)

## 📡 API Endpoints

### Health Check

```bash
curl http://localhost:8000/api/health/
```

Response:
```json
{
  "status": "healthy",
  "service": "IoT Sensor API"
}
```

### Get Recent Readings

```bash
curl http://localhost:8000/api/readings/?limit=10
```

Response:
```json
{
  "success": true,
  "count": 10,
  "data": [...]
}
```

## 🔒 Security Notes

⚠️ **For Production**:

1. Change `SECRET_KEY` in settings.py
2. Set `DEBUG = False`
3. Configure proper `ALLOWED_HOSTS`
4. Use environment variables for Firebase credentials
5. Enable MQTT authentication
6. Use SSL/TLS for WebSocket (wss://)
7. Implement proper user authentication
8. Set up firewall rules for Redis and MQTT

## 📈 Scaling

For production deployments:

- Use Redis Cluster for Channel Layer
- Deploy multiple Daphne instances with load balancer
- Use managed MQTT broker (AWS IoT, Azure IoT Hub)
- Separate MQTT consumer as standalone service
- Use Firebase project with proper quotas

## 🧪 Development

### Add New Sensor Types

1. Add new MQTT topic subscription in `mqtt_topics/consumers.py`
2. Create new WebSocket routing in `dashboard/routing.py`
3. Update dashboard template with new visualization

### Extend Persistence

Modify `persistence/persistence_engine.py` to:
- Add more Firebase collections
- Implement data transformation
- Add caching layer
- Integrate with other databases

## 📝 License

This project is provided as-is for educational and development purposes.

## 🤝 Contributing

Contributions welcome! Areas for improvement:
- Add authentication/authorization
- Implement historical data charts
- Add sensor alerts/notifications
- Create mobile app
- Add data export functionality
- Implement sensor configuration UI

## 📞 Support

For issues:
1. Check Redis and Mosquitto are running
2. Review console logs from both terminals
3. Verify Firebase configuration
4. Test MQTT directly with mosquitto_pub/sub

---

**Built with**: Django, Channels, MQTT, Redis, Firebase, WebSockets

**Architecture**: ASGI, Async/Await, Pub/Sub Pattern, Real-time Streaming
