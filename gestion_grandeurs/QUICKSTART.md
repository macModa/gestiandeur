# Quick Start Guide

## 🚀 Get Up and Running in 5 Minutes

### Step 1: Install System Dependencies

```bash
# Update system
sudo apt-get update

# Install Redis
sudo apt install -y redis
sudo systemctl start redis-server
sudo systemctl enable redis-server

# Verify Redis
redis-cli ping  # Should return PONG

# Install Mosquitto
sudo apt install -y mosquitto mosquitto-clients
sudo systemctl start mosquitto
sudo systemctl enable mosquitto

# Verify Mosquitto
sudo systemctl status mosquitto
```

### Step 2: Setup Python Environment

```bash
cd /home/jesselee/gestion_grandeurs

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Step 3: Initialize Django

```bash
# Run migrations
python manage.py makemigrations
python manage.py migrate

# Create superuser (optional)
python manage.py createsuperuser
```

### Step 4: Run the Application

**Open 2 separate terminals:**

#### Terminal 1 - MQTT Consumer
```bash
cd /home/jesselee/gestion_grandeurs
source venv/bin/activate
mqttasgi --host localhost --port 1883 gestion_grandeurs.asgi:application
```

#### Terminal 2 - Django Server
```bash
cd /home/jesselee/gestion_grandeurs
source venv/bin/activate
daphne -b 0.0.0.0 -p 8000 gestion_grandeurs.asgi:application
```

### Step 5: Test the System

#### Open Dashboard
Visit: http://localhost:8000/dashboard/

#### Publish Test Data (Terminal 3)
```bash
# Send temperature data
mosquitto_pub -h localhost -t sensor/temperature -m '{"val":25.5,"dep":"lab1"}'
mosquitto_pub -h localhost -t sensor/temperature -m '{"val":28.0,"dep":"lab2"}'
mosquitto_pub -h localhost -t sensor/temperature -m '{"val":22.3,"dep":"lab3"}'
```

#### Watch the Magic! ✨
- Dashboard updates in real-time
- Values change instantly
- Logs appear automatically
- Data flows: MQTT → Redis → WebSocket → Browser

## 🔍 Verify Everything Works

### Check Redis
```bash
redis-cli ping
# Should return: PONG
```

### Check Mosquitto
```bash
mosquitto_sub -h localhost -t sensor/temperature
# In another terminal:
mosquitto_pub -h localhost -t sensor/temperature -m "test"
# You should see "test" appear in the subscriber
```

### Check WebSocket Connection
Open browser console on dashboard page, you should see:
```
Connected to sensor stream
```

## 📝 Common Issues

### Port 8000 Already in Use
```bash
# Find and kill process
sudo lsof -i :8000
sudo kill -9 <PID>
```

### Redis Not Running
```bash
sudo systemctl restart redis-server
sudo systemctl status redis-server
```

### Mosquitto Not Running
```bash
sudo systemctl restart mosquitto
sudo systemctl status mosquitto
```

### Can't Connect to WebSocket
1. Make sure Daphne is running on port 8000
2. Check browser console for errors
3. Try accessing http://127.0.0.1:8000/dashboard/ instead of localhost

## 🎯 Next Steps

1. **Configure Firebase** (optional): Follow instructions in README.md
2. **Explore Admin Panel**: http://localhost:8000/admin/
3. **Check API**: http://localhost:8000/api/health/
4. **Customize Dashboard**: Edit `dashboard/templates/dashboard/dashboard.html`
5. **Add More Sensors**: Modify `mqtt_topics/consumers.py`

## 🧪 Test Commands

```bash
# Continuous testing - run in loop
while true; do
  mosquitto_pub -h localhost -t sensor/temperature -m "{\"val\":$((RANDOM % 40 + 10)),\"dep\":\"lab$((RANDOM % 3 + 1))\"}"
  sleep 2
done
```

## 📚 URLs Reference

- **Home**: http://localhost:8000/
- **Dashboard**: http://localhost:8000/dashboard/
- **Admin**: http://localhost:8000/admin/
- **API Health**: http://localhost:8000/api/health/
- **API Readings**: http://localhost:8000/api/readings/

---

**Need Help?** Check the main README.md for detailed documentation.
