# DragonArt System Monitor

A simple system monitoring dashboard built with Python, Flask, and psutil.

## Features
- Live CPU, RAM, disk, and network usage
- Auto-refreshing web dashboard with JavaScript polling `/api/metrics`
- High CPU/RAM usage warning banner when usage crosses a threshold

## Tech Stack
- Python 3
- Flask
- psutil
- HTML/CSS/JS

## How to Run

```bash
pip install -r requirements.txt
python app.py
```

Then visit [http://127.0.0.1:5000](http://127.0.0.1:5000) in the browser.
