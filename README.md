# ⚡ Jarvis AI - IP Address Intelligence & Network Scanner

A high-performance, multi-threaded network diagnostic and OSINT automation tool built in Python. This tool combines low-level socket scanning with live IP intelligence data extraction and presents it via an interactive, cyberpunk-inspired terminal UI.

## 🚀 Key Features & Architectural Workflow

### 1. Multi-Threaded Port Scanning Engine
* **Concurrency:** Utilizes Python's `threading` library paired with a synchronized thread-safe `queue.Queue()` data structure.
* **Performance:** Spawns 100 concurrent worker threads to sweep common structural ports (1-1024) in seconds.
* **Network Tuning:** Implements optimal socket timeouts (`s.settimeout(0.5)`) tailored for rapid local interface diagnostics.

### 2. Live OSINT & GeoIP Data Extraction
* **Real-time API Integration:** Uses the `requests` library to query external geolocation databases if the target is public-facing.
* **Context Resolution:** Automatically extracts critical network metrics including Country, Region, City, ISP, and Autonomous System Numbers (ASN).
* **Smart Fallbacks:** Dynamically identifies RFC 1918 Private/LAN network ranges and gracefully switches metrics to internal subnet configurations.

### 3. Optimized Subprocess Vulnerability Probe
* **Service Detection:** Checks for the availability of system binary routing paths (`shutil.which("nmap")`).
* **Latency Bypass:** Instead of scanning standard 1000 ports blindly, the script dynamically formats targeted flags (`-n -Pn -sV --version-light -T4`) strictly passing the custom array of discovered open ports to eliminate heavy reverse-DNS network delays.

### 4. Interactive Rich CLI Interface
* **Dynamic Feedback UI:** Leveraged `rich.progress` bars alternating adaptive color schemes (`green` and `magenta`) simulating background engine tasks.
* **Context Tables & Panels:** Dynamically adjusts system Threat Levels (`LOW` / `MEDIUM`), structural Trust Scores, and status layouts based on active open ports found on the device interface.

---

## 🛠️ Tech Stack & Dependencies Used
* **Core Language:** Python 3
* **Standard Networking & Concurrency:** `socket`, `threading`, `queue`, `subprocess`, `shutil`
* **Third-Party UI Libraries:** `requests`, `rich`

---

## 💻 How to Setup and Run

### 1. Clone the Repository
```bash
git clone [https://github.com/YOUR_USERNAME/Jarvis-IP-Intelligence-Scanner.git](https://github.com/YOUR_USERNAME/Jarvis-IP-Intelligence-Scanner.git)
cd Jarvis-IP-Intelligence-Scanner

2. Install Python Dependencies
```bash
 pip install requests rich
```

3. Install System Dependency (Optional but recommended for Banner Grabbing)
```bash
 sudo apt install nmap
```

4. Run the Script
```bash
 python3 ip_intelligence.py
 
 ``` 
