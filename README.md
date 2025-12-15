# SysWatch

Outil de surveillance système en Python - Projet d'apprentissage progressif

## Installation

```bash
# Activer l'environnement virtuel
mon_env\Scripts\activate

# Installer les dépendances
pip install psutil
```

## Utilisation

```bash
# Version basique (v1) - Affichage simple
python syswatch/syswatch_v1.py

# Version modulaire (v2) - Code structuré
python syswatch/syswatch_v2.py

# Version avancée (v3) - Export et statistiques
python syswatch/syswatch_v3.py --continu --intervalle 30 --nombre 10
```

## Structure du projet

```
syswatch/
├── syswatch_v1.py    # Collecte basique
├── syswatch_v2.py    # Architecture modulaire
├── syswatch_v3.py    # Export CSV/JSON + stats
├── collector.py      # Module de collecte
└── traitement.py     # Traitement des données
```

## Fonctionnalités

- **Collecte** : CPU, RAM, disques
- **Export** : CSV, JSON
- **Statistiques** : Moyennes, pics, détection seuils
- **CLI** : Arguments ligne de commande

## Prérequis

- Python 3.11+
- psutil 7.1+
- Modules standard : platform, csv, json, sqlite3

---

📖 Voir `tp-syswatch.md` pour le TP complet

