import platform
import psutil

def convert_to_go(size):
    # Fonction de conversion des grandeurs (bytes -> Go)
    go = size / (1024 ** 3)
    return go

def collecter_info_systeme():
    # Fonction de collecte d'infos système
    return {
        "OS": platform.system(),
        "Version": platform.version(),
        "Architecture": platform.machine(),
        "Hostname": platform.node(),
        "Python": platform.python_version(),
    }

def collecter_cpu():
    # Fonction de collecte d'infos CPU
    logical_cores = psutil.cpu_count(logical=True)
    physical_cores = psutil.cpu_count(logical=False)
    usage_percent = psutil.cpu_percent(interval=1)
    return {
        "Coeurs physiques": physical_cores,
        "Coeurs logiques": logical_cores,
        "Utilisation": round(usage_percent, 1),
    }

def collecter_memoire():
    # Fonction de collecte d'infos RAM
    mem = psutil.virtual_memory()
    return {
        "Total": round(convert_to_go(mem.total), 2),
        "Disponible": round(convert_to_go(mem.available), 2),
        "Utilisation": round(mem.percent, 2),
    }

def collecter_disques():
    # Fonction de collecte d'infos Disque
    partitions = psutil.disk_partitions()
    for p in partitions:
        try:
            l = p.mountpoint
            u = psutil.disk_usage(p.mountpoint).percent
        except ValueError:
            print("Vous n'avez pas la permission pour voir les partitions")
    return {
        "Utilisation": u,
        "Lettre disque": l,
    }