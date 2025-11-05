# 🐳 Docker Deployment Guide

## Quick Start

### 1. Create .env file

```bash
cp .env.example .env
```

Edit `.env` with your configuration (the defaults should work for Docker).

### 2. Build and start all services

```bash
docker-compose up --build
```

This will start:
- **Redis** (port 6379)
- **Mosquitto MQTT** (port 1883, WebSocket 9001)
- **Django Web App** (port 8000)
- **MQTT Consumer**

### 3. Access the application

- **Dashboard**: http://localhost:8000/dashboard/
- **Home**: http://localhost:8000/
- **API**: http://localhost:8000/api/health/

### 4. Test with MQTT

From your host machine or inside the mosquitto container:

```bash
# Publish test message
docker exec -it gestion_mosquitto mosquitto_pub -h localhost -t sensor/temperature -m '{"val":25.5,"dep":"lab1"}'

# Or from host (if mosquitto-clients installed)
mosquitto_pub -h localhost -t sensor/temperature -m '{"val":26.0,"dep":"lab2"}'
```

Watch the dashboard update in real-time!

## Docker Commands

### Start services
```bash
docker-compose up -d
```

### Stop services
```bash
docker-compose down
```

### View logs
```bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f web
docker-compose logs -f mqtt_consumer
docker-compose logs -f mosquitto
docker-compose logs -f redis
```

### Rebuild after code changes
```bash
docker-compose up --build
```

### Run Django commands
```bash
# Migrations
docker-compose exec web python manage.py migrate

# Create superuser
docker-compose exec web python manage.py createsuperuser

# Django shell
docker-compose exec web python manage.py shell
```

### Clean up (remove volumes)
```bash
docker-compose down -v
```

## Architecture

```
┌─────────────────────────────────────────────┐
│            Docker Network                   │
│                                             │
│  ┌──────────────┐      ┌──────────────┐   │
│  │  Mosquitto   │      │    Redis     │   │
│  │  (MQTT)      │      │  (Channel)   │   │
│  │  :1883       │      │  :6379       │   │
│  └───────┬──────┘      └──────┬───────┘   │
│          │                    │            │
│  ┌───────┴────────────────────┴───────┐   │
│  │      MQTT Consumer                 │   │
│  │  (mqttasgi)                        │   │
│  └────────────────┬───────────────────┘   │
│                   │                        │
│  ┌────────────────┴───────────────────┐   │
│  │      Django Web                    │   │
│  │  (Daphne ASGI)                     │   │
│  │  :8000                             │   │
│  └────────────────────────────────────┘   │
│                   │                        │
└───────────────────┼────────────────────────┘
                    │
            Browser/Client
```

## Environment Variables

Key variables in `.env`:

```bash
# Django
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Redis (use service name in Docker)
REDIS_HOST=redis
REDIS_PORT=6379

# MQTT (use service name in Docker)
MQTT_BROKER_HOST=mosquitto
MQTT_BROKER_PORT=1883

# Firebase (optional)
FIREBASE_DATABASE_URL=https://your-project.firebaseio.com
```

## Troubleshooting

### Services won't start
```bash
# Check logs
docker-compose logs

# Restart services
docker-compose restart
```

### Port already in use
Change ports in `docker-compose.yml`:
```yaml
ports:
  - "8001:8000"  # Use different host port
```

### MQTT connection issues
```bash
# Test MQTT from inside container
docker exec -it gestion_mosquitto mosquitto_sub -h localhost -t "sensor/#" -v
```

### Redis connection issues
```bash
# Test Redis
docker exec -it gestion_redis redis-cli ping
```

## Production Deployment

For production:

1. **Disable DEBUG**: Set `DEBUG=False` in `.env`
2. **Change SECRET_KEY**: Generate a new secure key
3. **Configure ALLOWED_HOSTS**: Add your domain
4. **Enable MQTT auth**: Uncomment authentication in `mosquitto.conf`
5. **Use SSL/TLS**: Add reverse proxy (nginx) with HTTPS
6. **Secure Redis**: Add password in `docker-compose.yml`
7. **Firebase credentials**: Use Docker secrets or volumes

Example with nginx:
```yaml
services:
  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
      - ./ssl:/etc/nginx/ssl
    depends_on:
      - web
```

## Firebase Setup

To use Firebase persistence:

1. Place `firebase-credentials.json` in `persistence/` directory
2. Update `.env` with Firebase config
3. Restart containers

```bash
docker-compose restart web mqtt_consumer
```

## Backup Data

```bash
# Backup Redis data
docker exec gestion_redis redis-cli BGSAVE

# Copy Redis dump
docker cp gestion_redis:/data/dump.rdb ./backup/

# Backup Mosquitto data
docker cp gestion_mosquitto:/mosquitto/data ./backup/mosquitto/
```

## Scaling

To run multiple web instances:

```bash
docker-compose up --scale web=3
```

Add a load balancer (nginx/traefik) to distribute traffic.

---

**Ready to deploy!** 🚀

For development, just run:
```bash
docker-compose up
```

For production, review security settings first.
