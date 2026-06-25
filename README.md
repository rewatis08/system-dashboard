## System Health Dashboard

A real-time system monitoring dashboard built during a systems department internship. Tracks CPU, RAM, disk, and network usage — logs historical data to a database, visualizes trends on a live web interface, and sends automated email alerts when thresholds are exceeded.

## Features
-Live terminal monitor — real-time CPU, RAM, disk, and network stats refreshing every 2 seconds
-Database logging — metrics saved to SQLite every 60 seconds for historical tracking
-Web dashboard — browser-based interface with live stat cards and Chart.js trend charts
-Email alerts — automated Gmail notifications when any metric exceeds its threshold
-Threshold recovery — alerts fire once per breach and reset when the metric recovers

## Tech Stack
Language Python · Web framework Flask · Database SQLite · Frontend charts Chart.js · System metrics psutil · Email alerts smtplib

## How to Run

Install dependencies:
pip install flask psutil

Start the web dashboard:
python app.py

Open in browser:
http://localhost:5000

Start the database logger:
python logger.py

Start the alert monitor:
python alerts.py

## Screenshots

### Live Dashboard
![Dashboard](screenshots/dashboard.png)

### Terminal Logger
![Logger](screenshots/logger.png)

### Email Alert
![Alert](screenshots/alert.png)

## Project Structure
system-dashboard/
├── monitor.py         # Week 1 — live terminal system monitor
├── logger.py          # Week 2 — logs metrics to SQLite every 60s
├── read_data.py       # Week 2 — reads and prints saved data from DB
├── app.py             # Week 3 — Flask web server and REST API
├── alerts.py          # Week 4 — email alert system with thresholds
├── metrics.db         # SQLite database (auto-created on first run)
├── templates/
│   └── dashboard.html # Web dashboard with live charts
└── README.md

## Configuration
Alert thresholds
Edit the THRESHOLDS dictionary in alerts.py to set your own limits:
THRESHOLDS = {
    'cpu':  90,   # alert if CPU exceeds 90%
    'ram':  85,   # alert if RAM exceeds 85%
    'disk': 80    # alert if disk exceeds 80%
}

Gmail setup
To enable email alerts, add your Gmail address and app password in alerts.py:
MY_EMAIL     = "rewatis087576@gmail.com"
APP_PASSWORD = "mwcjpdawhtbyejxc"
*A Gmail App Password is required (not your regular password). Generate one at myaccount.google.com → Security → App passwords.

## API Endpoints
The Flask app exposes two REST endpoints used by the dashboard:
Endpoint           Description
GET /api/live       Returns current CPU, RAM, and disk as JSON
GET /api/history    Returns last 20 logged readings from the database

## What I Learned
*Reading OS-level system metrics using psutil and the /proc filesystem
*Designing and querying a SQLite database schema for time-series data
*Building a REST API with Flask and consuming it with JavaScript
*Automating email notifications using Python's smtplib with Gmail SMTP
*Git version control and GitHub project documentation

## Future Improvements
Add user authentication to the web dashboard
Support monitoring multiple machines over a network
Add Slack/SMS alerts alongside email
Deploy the dashboard to a cloud server (AWS / Render)
Add CPU temperature and process-level monitoring

Author
Rewati
System Department Intern 
DY Patil International University