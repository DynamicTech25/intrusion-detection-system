## AI-Powered Intrusion Detection System (IDS)

An AI-driven Intrusion Detection System built with Python, Docker, NGINX, and SQLite for monitoring suspicious web traffic in real time. The project analyzes NGINX access logs, detects malicious behavior patterns such as request bursting and abnormal traffic activity, stores alerts in a database, and visualizes detections through a live dashboard.

# Project Overview

This project simulates a lightweight Security Operations Center (SOC) monitoring environment where web traffic is continuously analyzed for suspicious activities.

# The IDS works by:

- Monitoring NGINX access logs
- Detecting abnormal request patterns
- Storing detections in SQLite
- Displaying alerts on a web dashboard
- Running fully containerized with Docker Compose
- Securing traffic with HTTPS using Let's Encrypt SSL

# Features
- Real-time NGINX log monitoring
- Statistical anomaly detection
- Per-IP threat analysis
- Global traffic spike detection
- GeoIP threat intelligence
- Automatic IP blocking
- Live Flask dashboard
- SQLite alert storage
- Dockerized deployment
- Persistent storage
- Threat severity scoring

# Architecture
- Internet Traffic
       │
       ▼
-  NGINX Reverse Proxy
       │
       ▼
-  Nextcloud Application
       │
       ▼
- NGINX Access Logs
       │
       ▼
-  IDS Engine (Python)
       │
       ▼
-  SQLite Database
       │
       ▼
- IDS Dashboard (Flask)

![Architecture](screenshots/architecture.png)


# Tech Stack
- Python
- Flask
- SQLite
- Docker
- Docker Compose
- NGINX
- Let's Encrypt SSL
- Linux (Ubuntu)
- Chart.js
- GeoIP API

## Project Structure

```text
/home/
ubuntu
│
├── docker-compose.yml
│
├── nginx/
│   └── nginx.conf
│
├── detector/
│   │
│   ├── app/
│   │   ├── main.py
│   │   ├── detector.py
│   │   ├── monitor.py
│   │   ├── notifier.py
│   │   ├── blocker.py
│   │   ├── geoip.py
│   │   ├── database.py
│   │   ├── dashboard.py
│   │   ├── state.py
│   │   ├── unbanner.py
│   │   └── email_notifier.py
│   │
│   ├── storage/
│   │   ├── ids.db
│   │   └── state.json
│   │
│   ├── screenshots/
│   │   ├── dashboard.png
│   │   ├── geoip-alert.png
│   │   └── blocked-ip.png
│   │
│   ├── requirements.txt
│   ├── Dockerfile
│   ├── README.md
│   └── .gitignore
│
└── letsencrypt/
```


# Dashboard Preview

## Main Dashboard

![Dashboard-Overview](screenshots/secured-dashboard.png)

## Threat Detection

![Threat-Alerts](screenshots/recent-threat-alerts.png)

# Detection Logic

The IDS currently focuses on identifying suspicious high-frequency traffic behavior.

Example detection scenarios:

- Excessive repeated requests from a single IP
- Rapid request bursts within short intervals
- Abnormal traffic spikes against the Nextcloud instance

# When suspicious activity is detected:

- The event is logged
- The source IP is captured
- The request path is stored
- The timestamp is recorded
- The alert appears on the dashboard

## Docker Services

# IDS Engine

Responsible for:

- Reading NGINX logs
- Parsing requests
- Detecting suspicious traffic
- Writing alerts to SQLite

# IDS Dashboard

Responsible for:

- Displaying alerts visually
- Reading from SQLite
- Providing monitoring visibility

# NGINX Reverse Proxy

Responsible for:

- Routing traffic to Nextcloud
- Generating access logs
- SSL termination
- Reverse proxy management

# Nextcloud

Acts as the protected target application being monitored by the IDS.

## Networking

All containers communicate through a shared Docker network:

ubuntu_hng_net

Containers connected:

nginx
nextcloud
ids_engine
ids_dashboard

![Container](screenshots/container-running.png)

![Log-Watcher](screenshots/ids-log-watcher.png)

## HTTPS Security

HTTPS was implemented using:

Certbot
Let's Encrypt SSL certificates

The dashboard is securely accessible through:

https://ids.dynamicinitiative.online

HTTP traffic is automatically redirected to HTTPS.

# Setup Instructions
- Clone Repository
git clone <your-repository-url>
- cd /home/ubuntu
- Build and Start Containers
  - docker compose up -d --build
- Check Running Containers
  - docker ps
- View Logs
  - docker logs ids_engine
  - docker logs ids_dashboard
  - docker logs nginx

# Example Detection Output
[ALERT]
IP: 192.168.1.10
Type: Request Burst
Path: /login
Time: 2026-05-27 10:15:22

# Future Improvements

Future enhancements may include:

- Machine learning anomaly detection
- IP reputation feeds
- Rate limiting integration
- Threat intelligence enrichment
- WAF integration
- SIEM integration
- Prometheus monitoring
- Kubernetes deployment

# Learning Outcomes

This project helped reinforce practical knowledge in:

Docker networking
Reverse proxy configuration
NGINX log management
Python-based detection engineering
SQLite database integration
HTTPS implementation
Linux server administration
SOC-style monitoring workflows

![HTTPS](https://img.shields.io/badge/Security-HTTPS-green)

![Dockerized](https://img.shields.io/badge/Container-Docker-blue)

![AWS](https://img.shields.io/badge/Hosted-AWS-orange)

## Author

Damilola Balogun

Cloud Security | Cybersecurity | DevOps | Detection Engineering

# License

This project is for educational and research purposes.
