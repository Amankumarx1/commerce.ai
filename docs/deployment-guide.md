# Accounts.AI — Cloud Deployment & Scaling Guide

This guide details the production deployment architecture for hosting Accounts.AI at scale across universities and enterprise lab environments.

## 🏗️ Production Architecture

```mermaid
graph LR
    A[Client Browser / Mobile App] -->|HTTPS| B(Cloudflare CDN / WAF)
    B -->|Load Balancing| C[Nginx Reverse Proxy]
    C -->|WSGI / Gunicorn| D[Flask Application Instances]
    D -->|Session / Cache| E[(Redis Cluster)]
    D -->|Persistent Data| F[(PostgreSQL Database)]
    D -->|Async Tasks| G[Celery Workers]
```

## 🚀 Deployment Steps

1. **Environment Setup**: Provision an Ubuntu 24.04 LTS server or AWS EC2 instance. Install Docker, Docker Compose, Nginx, and Git.
2. **Database Migration**: Configure the production `DATABASE_URI` in `.env` to point to your managed PostgreSQL instance. Run migrations: `python database/seed.py`.
3. **Gunicorn & Systemd**: Configure Gunicorn with 4 worker processes per CPU core to handle concurrent classroom traffic efficiently.
4. **Redis Caching**: Enable Redis caching for leaderboard rankings and AI Copilot prompt history to maintain sub-100ms response times.
