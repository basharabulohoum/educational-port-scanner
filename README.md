# Educational Port Scanner

> **For educational and authorized testing only.** Only scan systems you own or have explicit permission to test.

A simple Python (Flask) web app that checks whether common TCP ports are open on a given host. Built for learning about networking and port scanning concepts.

## Features

- Input field for an IP address or domain name
- Scans common ports: **21 (FTP), 22 (SSH), 80 (HTTP), 443 (HTTPS)**
- Clean dark-mode dashboard showing **Open / Closed** status for each port
- Summary counts of open and closed ports
- Concurrent scanning for fast results

## Disclaimer

This tool is for **educational and authorized testing only**. Port scanning systems you do not own or have permission to test may be illegal and is against the terms of service of many networks. Always obtain explicit permission before scanning any system.

## Getting Started

### Prerequisites

- Python 3.9+

### Installation

```bash
git clone https://github.com/<your-username>/educational-port-scanner.git
cd educational-port-scanner
pip install -r requirements.txt
```

### Running

```bash
python app.py
```

Then open http://localhost:5000 in your browser.

## How It Works

The app uses Python's `socket` library to attempt a TCP connection to each of the four ports on the target host. A successful connection means the port is **open**; a refused or timed-out connection means it is **closed**. Scans run concurrently using a thread pool for speed.

## Project Structure

```
educational-port-scanner/
├── app.py              # Flask backend + scanning logic
├── requirements.txt   # Python dependencies
├── static/
│   ├── style.css       # Dark-mode dashboard styles
│   └── app.js          # Frontend scan logic
├── templates/
│   └── index.html      # Dashboard UI
└── README.md
```

## License

MIT
