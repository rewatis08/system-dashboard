import psutil
import time
import os

def get_stats():
    cpu    = psutil.cpu_percent(interval=1)
    ram    = psutil.virtual_memory()
    disk   = psutil.disk_usage('/')
    net    = psutil.net_io_counters()
    return cpu, ram, disk, net

def format_bytes(bytes):
    if bytes >= 1e9:
        return f"{bytes / 1e9:.1f} GB"
    return f"{bytes / 1e6:.0f} MB"

print("Starting System Monitor... Press Ctrl+C to stop.\n")

while True:
    os.system('cls' if os.name == 'nt' else 'clear')

    cpu, ram, disk, net = get_stats()

    print("=" * 40)
    print("       SYSTEM HEALTH MONITOR")
    print("=" * 40)

    print(f"\n  CPU Usage    : {cpu:.1f}%")

    ram_used  = format_bytes(ram.used)
    ram_total = format_bytes(ram.total)
    print(f"  RAM Usage    : {ram.percent:.1f}%  ({ram_used} / {ram_total})")

    disk_used  = format_bytes(disk.used)
    disk_total = format_bytes(disk.total)
    print(f"  Disk Usage   : {disk.percent:.1f}%  ({disk_used} / {disk_total})")

    sent = format_bytes(net.bytes_sent)
    recv = format_bytes(net.bytes_recv)
    print(f"  Network Sent : {sent}")
    print(f"  Network Recv : {recv}")

    print("\n" + "=" * 40)
    print("  Refreshing every 2 seconds...")

    time.sleep(2) 
