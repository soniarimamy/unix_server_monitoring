import socket
import psutil


def get_server_info():
    return socket.gethostbyname(socket.gethostname())


def get_cpu_info():
    cpu_usage = psutil.cpu_percent(interval=1)
    cpu_available = round(100 - cpu_usage, 2)
    cpu_status = "Normal" if cpu_usage < 90 else "Saturé"
    cpu_status_class = "status-normal" if cpu_usage < 90 else "status-full"
    return cpu_usage, cpu_available, cpu_status, cpu_status_class


def get_hdd_info():
    disk = psutil.disk_usage('/')
    disk_total = round(disk.total / (1024**3), 2)
    disk_used = round(disk.used / (1024**3), 2)
    disk_free = round(disk.free / (1024**3), 2)
    disk_percent = disk.percent
    disk_status = "Normal" if disk_percent < 90 else "Plein"
    disk_status_class = "status-normal" if disk_percent < 90 else "status-full"
    return disk_total, disk_used, disk_free, disk_status, disk_status_class


def get_ram_info():
    mem = psutil.virtual_memory()
    ram_total = round(mem.total / (1024**3), 2)
    ram_used = round(mem.used / (1024**3), 2)
    ram_available = round(mem.available / (1024**3), 2)
    ram_percent = mem.percent
    ram_status = "Normal" if ram_percent < 85 else "Pleine"
    ram_status_class = "status-normal" if ram_percent < 85 else "status-full"
    return ram_total, ram_used, ram_available, ram_status, ram_status_class
