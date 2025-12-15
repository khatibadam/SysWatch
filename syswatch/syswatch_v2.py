import collector as col
from datetime import datetime

timestamp = datetime.now().isoformat(sep=" ", timespec="seconds")

def afficher_systeme(sysinfo):
    # Fonction d'affichage d'infos système depuis le dictionnaire
    print("\n=== Système ===")
    print(
        f"  OS: {sysinfo['OS']}\n"
        f"  Version: {sysinfo['Version']}\n"
        f"  Architecture: {sysinfo['Architecture']}\n"
        f"  Hostname: {sysinfo['Hostname']}\n"
        f"  Python: {sysinfo['Python']}"
    )

def afficher_cpu(cpuinfo):
    # Fonction d'affichage d'infos CPU depuis le dictionnaire
    print("\n=== CPU ===")
    print(
        f"  Coeurs physiques: {cpuinfo['Coeurs physiques']}\n"
        f"  Coeurs logiques: {cpuinfo['Coeurs logiques']}\n"
        f"  Utilisation: {cpuinfo['Utilisation']}%"
    )

def afficher_memoire(meminfo):
    # Fonction d'affichage d'infos mémoire depuis le dictionnaire
    print("\n=== Mémoire ===")
    print(
        f"  Total: {meminfo['Total']} Go\n"
        f"  Disponible: {meminfo['Disponible']} Go\n"
        f"  Utilisation: {meminfo['Utilisation']}%"
    )

def afficher_disques(disques):
    # Fonction d'affichage d'infos disques depuis le dictionnaire
    print("\n=== Disques ===")
    for mountpoint in disques.items():
        print(f"  {disques['Lettre disque']} : {disques['Utilisation']}% utilisé")

def collecter_tout():
    sysinfo = col.collecter_info_systeme()
    cpuinfo = col.collecter_cpu()
    meminfo = col.collecter_memoire()
    disques = col.collecter_disques()

    print(f"Timestamp: {timestamp}\n")
    afficher_systeme(sysinfo)
    afficher_cpu(cpuinfo)
    afficher_memoire(meminfo)
    afficher_disques(disques)

if __name__ == "__main__":
    # Point d'entrée du script
    print("=== SysWatch v2.0 ===")
    collecter_tout()