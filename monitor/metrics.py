import psutil

def get_cpu_usage():
    """Return CPU usage percentage."""
    # sample over a short interval so it's not always 0
    return psutil.cpu_percent(interval=0.5)


def get_ram_usage():
    """Return RAM usage statistics."""
    mem = psutil.virtual_memory()
    return {
        "total": mem.total,
        "used": mem.used,
        "percent": mem.percent
    }


def get_disk_usage():
    """Return Disk usage percentage."""
    disk = psutil.disk_usage('/')
    return disk.percent


def get_network_io():
    """Return Network bytes sent and received."""
    net = psutil.net_io_counters()
    return {
        "bytes_sent": net.bytes_sent,
        "bytes_recv": net.bytes_recv
    }


def get_all_metrics():
    """Return all system metrics as a dictionary."""
    cpu = get_cpu_usage()
    ram = get_ram_usage()
    return {
        "cpu_percent": cpu,
        "ram": ram,
        "disk_percent": get_disk_usage(),
        "network": get_network_io(),
        "high_cpu": cpu > 80,
        "high_ram": ram["percent"] > 80
    }