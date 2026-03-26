# DragonArt System Monitor

A minimal system monitoring dashboard built with **Python**, Flask, and psutil. It runs locally and gives you a quick view of your machine's health in real time.

## Why I built this

I wanted a small, resume-friendly project that shows I can go beyond scripts and build a complete **tool**: backend metrics, a web API, and a live-updating UI. It also complements my Algorithm Visualizer project by focusing on systems and monitoring instead of DSA.

## Features

- Live CPU, RAM, disk, and network usage pulled via psutil  
- Auto-refreshing dashboard (polls `/api/metrics` every few seconds with JavaScript)  
- High CPU / high RAM usage warning banner when thresholds are crossed  
- Clean, dark UI that's easy to glance at while working

## Tech stack

- Python 3  
- Flask (web server + JSON API)  
- psutil (system metrics)  
- HTML, CSS, JavaScript (front-end dashboard)

## Getting started

1. Clone the repo:

   ```bash
   git clone https://github.com/DragonArt404/system-monitor-dashboard.git
   cd system-monitor-dashboard
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Run the app:

   ```bash
   python app.py
   ```

4. Open your browser and go to:

   ```text
   http://127.0.0.1:5000
   ```

You should see the dashboard updating CPU, RAM, disk, and network usage in real time.

## Possible extensions

- Per-core CPU usage and system uptime  
- Simple history graph (last N seconds of CPU/RAM)  
- Docker container for easy deployment

---

Built by [DragonArt404](https://github.com/DragonArt404) as a small systems + dashboard practice project.