import platform
import psutil

def convert_to_go(size):
    # Fonction de conversion des grandeurs (bytes -> Go)
    go = size / (1024 ** 3)
    return go

def collecter_info_systeme():
    # Fonction de collecte d'infos système
    print(
        f"  OS: {platform.system()}\n"
        f"  Version: {platform.version()}\n"
        f"  Architecture: {platform.machine()}\n"
        f"  Hostname: {platform.node()}\n"
        f"  Python: {platform.python_version()}")

def cpuinf():
    # Fonction de collecte d'infos CPU
    print(
        f"  Coeurs physiques: {psutil.cpu_count()}\n"
        f"  Coeurs logiques: {psutil.cpu_count(logical=False)}\n"
        f"  Utilisation: {psutil.cpu_percent(interval=1)}%")

def meminf():
    # Fonction de collecte d'infos RAM
    mem = psutil.virtual_memory()
    print(
        f"  Total: {round(convert_to_go(mem.total), 2)} Go\n"
        f"  Disponible: {round(convert_to_go(mem.available), 2)} Go\n"
        f"  Utilisation: {round(mem.percent, 2)}%")

def diskinf():
    # Fonction de collecte d'infos Disque
    parts = psutil.disk_partitions()
    for p in parts:
        try:
            print(f"     {p.mountpoint} : {psutil.disk_usage(p.mountpoint).percent}% utilisé")
        except ValueError:
            print("Vous n'avez pas la permission pour voir les partitions")

if __name__ == "__main__":
    # Point d'entrée du script
    print("=== SysWatch v1.0 ===")
    print("\n=== Système ===")
    collecter_info_systeme()
    
    print ("\n=== CPU ===")
    cpuinf()

    print ("\n=== Mémoire ===")
    meminf()

    print ("\n=== Disques ===")
    diskinf()