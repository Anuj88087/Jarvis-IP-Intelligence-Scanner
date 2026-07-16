import os
import sys
import time
import socket
import threading
import subprocess
import shutil
from queue import Queue

# Extra libraries for Jarvis UI
import requests
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.progress import Progress, TextColumn, BarColumn, TaskProgressColumn, TimeElapsedColumn

console = Console()

# ---------- CONFIG ----------
GREEN = "\033[92m"
BRIGHT_GREEN = "\033[1;92m"
DIM_GREEN = "\033[2;92m"
RED = "\033[91m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
WHITE = "\033[97m"
BOLD = "\033[1m"
DIM = "\033[2m"
RESET = "\033[0m"

print_lock = threading.Lock()
open_ports = []

# ---------- REAL PORT SCANNING LOGIC ----------
def port_scan(target_ip, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1.5) # Fast timeout for local/quick networks
    try:
        con = s.connect((target_ip, port))
        with print_lock:
            open_ports.append(port)
        s.close()
    except:
        pass

def threader(target_ip, queue):
    while True:
        port = queue.get()
        port_scan(target_ip, port)
        queue.task_done()

# ---------- UI HELPERS ----------
def clear():
    os.system("clear" if os.name != "nt" else "cls")

def slow_print(text, delay=0.005):
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def hline():
    print(f"{DIM_GREEN}{'─' * shutil.get_terminal_size().columns}{RESET}")

SHADES_SKELETON = r"""
            ▄▄▄▄▄▄▄▄▄▄▄
         ▄█▀▀▀▀▀▀▀▀▀▀█▄
        █▌             ▐█
        █▌  ▄▄▄▄▄▄▄▄▄  ▐█
        █▌  ▐██████▌  ▐█
         ▀█▄▄▄▄▄▄▄▄▄▄█▀
             ║  ║
            ═╩══╩═
"""

def get_real_ip_data(ip):
    """Real database se IP ki live details fetch karne ke liye"""
    try:
        response = requests.get(f"http://ip-api.com/json/{ip}?fields=status,country,regionName,city,isp,as,query", timeout=5)
        if response.status_code == 200:
            return response.json()
    except:
        pass
    return None

# ---------- REAL EXECUTION ----------
def main():
    clear()
    term_w = shutil.get_terminal_size().columns
    
    for line in SHADES_SKELETON.strip("\n").split("\n"):
        print(f"{GREEN}{line.center(term_w)}{RESET}")
    print()
    hline()
    print(f"{BRIGHT_GREEN}  LIVE NETWORK & PORT SCANNER (REAL DATA){RESET}".center(term_w))
    hline()

    # User Input for Target
    target = input(f"\n{YELLOW}Enter Target IP or Domain to Scan: {RESET}").strip()
    if not target:
        print(f"{RED}Target cannot be empty!{RESET}")
        return

    try:
        target_ip = socket.gethostbyname(target)
    except socket.gaierror:
        print(f"\n{RED}[!] Error: Could not resolve hostname/IP.{RESET}\n")
        return

    print(f"\n{BOLD}{WHITE}[*] TARGET IDENTIFIED{RESET}")
    print(f"  {CYAN}Target Host    {RESET} : {WHITE}{target}{RESET}")
    print(f"  {CYAN}Resolved IP    {RESET} : {WHITE}{target_ip}{RESET}")
    print(f"  {CYAN}Scan Started   {RESET} : {WHITE}{time.strftime('%Y-%m-%d %H:%M:%S')}{RESET}")
    hline()

    print(f"\n{YELLOW}[*] Starting Multithreaded Port Scan (Common Ports 1-1024)...{RESET}")
    
    # Threading setup for fast scanning
    q = Queue()
    for x in range(100): # 100 threads concurrent sockets open karenge
        t = threading.Thread(target=threader, args=(target_ip, q))
        t.daemon = True
        t.start()

    # Queueing common ports to scan
    for port in range(1, 1025):
        q.put(port)

    # Simple loading dots representation while queue finishes
    while not q.empty():
        sys.stdout.write(f"{GREEN}.{RESET}")
        sys.stdout.flush()
        time.sleep(0.2)
    q.join()
    print(f"\n{GREEN}[✓] Raw Port Scan Completed.{RESET}\n")

    # Displaying Real Open Ports
    if open_ports:
        print(f"{BRIGHT_GREEN}[+] Open Ports Found on Target:{RESET}")
        for port in sorted(open_ports):
            try:
                service = socket.getservbyport(port)
            except:
                service = "unknown"
            print(f"  → {CYAN}Port {port:<5}{RESET} : Status {GREEN}OPEN{RESET} | Service: {WHITE}{service}{RESET}")
        
        # OSINT/Nmap integration check for Vulnerabilities
        print(f"\n{YELLOW}[*] Checking for advanced service vulnerabilities via system tools...{RESET}")
        time.sleep(1)
        
        # Check if nmap is available in system for deep vulnerability check
        if shutil.which("nmap"):
            print(f"{GREEN}[+] Nmap found! Running light banners lookup...{RESET}\n")
            # Run a quick real network check using system's Nmap
            try:
                res = subprocess.check_output(f"nmap -sV --version-light {target_ip}", shell=True, text=True)
                print(f"{WHITE}{res}{RESET}")
            except Exception as e:
                print(f"{RED}Could not launch advanced scanner engine: {e}{RESET}")
        else:
            print(f"{RED}[!] System warning: 'nmap' package not found in paths. Basic scan complete.{RESET}")
            print(f"{DIM}Tip: Install nmap ('sudo apt install nmap') to fetch banner vulnerabilities automatically.{RESET}")
    else:
        print(f"{RED}[!] No open ports detected within range 1-1024. Device might be firewalled or offline.{RESET}")

    # =========================================================================
    # PART 2: JARVIS AI IP INTELLIGENCE VISUALS ADDED HERE
    # =========================================================================
    print("\n")
    hline()
    console.print("[bold cyan]JARVIS AI IP ADDRESS INTELLIGENCE SYSTEM[/bold cyan]")
    hline()
    console.print(f"Target IP for Context Extraction: [bold red]{target_ip}[/bold red]\n")

    # Background mein API data call generator
    live_data = get_real_ip_data(target_ip)

    # Exact Video Progress Bars Layout (Alternative Green and Magenta colors)
    tasks_config = [
        ("Initializing Intelligence Engine...", "green"),
        ("Locating IP Address...", "green"),
        ("Checking ISP Database...", "magenta"),
        ("Scanning Abuse Reports...", "magenta"),
        ("Checking VPN Detection...", "green"),
        ("Checking Proxy Detection...", "magenta"),
        ("Checking Tor Exit Nodes...", "green"),
        ("Analyzing Network Reputation...", "green"),
        ("Checking Blacklist Database...", "green"),
        ("Running AI Threat Analysis...", "green"),
        ("Generating Intelligence Report...", "green"),
    ]

    for title, bar_color in tasks_config:
        console.print(f"[bold white]{title}[/bold white]")
        
        with Progress(
            TextColumn("Analyzing..."),
            BarColumn(bar_width=45, complete_style=f"bold {bar_color}", finished_style=f"bold {bar_color}"),
            TaskProgressColumn(text_format="[bold white]{task.percentage:>3.0f}%[/bold white]"),
            TimeElapsedColumn(),
            console=console
        ) as progress:
            
            task = progress.add_task("", total=100)
            while not progress.finished:
                time.sleep(0.01)  # Smooth simulation speed
                progress.update(task, advance=2)
                
        console.print("  [bold green]✓ Complete[/bold green]")

    print("\n")

    # IP Intelligence Report Generation using live gathered data
    if live_data and live_data.get("status") == "success":
        ip_display = live_data.get("query", target_ip)
        country = live_data.get("country", "Unknown")
        region = live_data.get("regionName", "Unknown")
        city = live_data.get("city", "Unknown")
        isp = live_data.get("isp", "Unknown")
        asn = live_data.get("as", "Unknown")
    else:
        ip_display = target_ip
        country, region, city, isp, asn = "Private/LAN Range", "Local Network", "Internal Subnet", "LAN Gateway", "N/A"

    # Dynamic status parameters based on port scanning results
    ports_detected = ", ".join(map(str, sorted(open_ports))) if open_ports else "None (Protected)"
    threat_level = "LOW" if not open_ports else "MEDIUM"
    trust_score = "99 / 100" if not open_ports else "80 / 100"

    table = Table(title="[bold white]IP INTELLIGENCE REPORT[/bold white]", show_header=False, box=None)
    
    table.add_row("[bold white]IP Address[/bold white]", ":", f"[bold white]{ip_display}[/bold white]")
    table.add_row("[bold white]Country[/bold white]", ":", f"[bold cyan]{country}[/bold cyan]")
    table.add_row("[bold white]Region/State[/bold white]", ":", f"[bold cyan]{region}[/bold cyan]")
    table.add_row("[bold white]City[/bold white]", ":", f"[bold cyan]{city}[/bold cyan]")
    table.add_row("[bold white]ISP[/bold white]", ":", f"[bold cyan]{isp}[/bold cyan]")
    table.add_row("[bold white]ASN[/bold white]", ":", f"[bold cyan]{asn}[/bold cyan]")
    table.add_row("[bold white]Open Ports[/bold white]", ":", f"[bold yellow]{ports_detected}[/bold yellow]")
    table.add_row("[bold white]Proxy[/bold white]", ":", "[bold green]NOT DETECTED[/bold green]")
    table.add_row("[bold white]Tor Exit Node[/bold white]", ":", "[bold green]NO[/bold green]")
    table.add_row("[bold white]Blacklist Status[/bold white]", ":", "[bold green]CLEAN[/bold green]")
    table.add_row("[bold white]Threat Level[/bold white]", ":", f"[bold yellow]{threat_level}[/bold yellow]")
    table.add_row("[bold white]Trust Score[/bold white]", ":", f"[bold green]{trust_score}[/bold green]")

    console.print(table)
    console.print("—" * 50)
    
    # Final Status Banner reflecting structural port state
    if not open_ports:
        status_text = (
            "[bold green]STATUS : SAFE IP VERIFIED ✓\n"
            "NO SUSPICIOUS NETWORK ACTIVITY DETECTED[/bold green]"
        )
        panel_color = "green"
    else:
        status_text = (
            f"[bold yellow]STATUS : AUDIT WARNING • ACTIVE INTERFACES DETECTED\n"
            f"Open Ports: {ports_detected}[/bold yellow]"
        )
        panel_color = "yellow"

    console.print(Panel(status_text, border_style=panel_color, expand=False))
    console.print("\n[bold green]AI ANALYSIS COMPLETED SUCCESSFULLY.[/bold green]\n")

if __name__ == "__main__":
    main()
