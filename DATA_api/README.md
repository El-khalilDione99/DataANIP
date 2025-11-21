# README – Pipeline d’Extraction des Données HDRO API

## Objectif

Ce projet permet d’extraire automatiquement les données du **Human Development Report Office (HDRO)** du **PNUD** via son API officielle.
L’objectif est de récupérer :

* **Tous les indicateurs disponibles** (codes + descriptions)
* **Les données de plusieurs pays et années**
* **Exporter les résultats en CSV** pour analyse et visualisation

---

## Contenu du pipeline

Le projet contient deux fonctions principales :

1. **`get_indicators(apikey)`**

   * Récupère la liste complète des indicateurs (IDH, espérance de vie, RNB, CO₂, etc.).
   * Résultat : un fichier `hdro_indicators.csv` contenant le code et la description de chaque indicateur.

2. **`extraction_data_hdro(countries, years, apikey)`**

   * Extrait toutes les données des indicateurs pour une liste de **pays** et **années**.
   * Résultat : un fichier `hdro_data.csv` avec les valeurs pour chaque indicateur, pays et année.

---

## ⚙️ Installation

1. **Cloner le dépôt**

   ```bash
   git clone https://gitlab.com/ton_projet/hdro.git
   cd hdro
   ```

2. **Créer un environnement virtuel**

   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   venv\Scripts\activate     # Windows
   ```

3. **Installer les dépendances**

   ```bash
   pip install -r requirements.txt
   ```

---

## Configuration de l’API

1. Crée un compte sur [https://hdrdata.org](https://hdrdata.org).
2. Vérifie ton email et récupère ta **clé API**.
3. Crée un fichier `.env` à la racine du projet :

```
HDRO_API_KEY=TA_CLE_API
```

> **Ne jamais mettre `.env` dans Git**. Utilise `.gitignore` pour le protéger.

4. Fournir un fichier `.env.example` pour ton équipe :

```
HDRO_API_KEY=VOTRE_CLE_API_ICI
```

* Après avoir cloné le dépôt, chaque membre de l’équipe doit copier `.env.example` en `.env` et y mettre sa propre clé API :

```bash
cp .env.example .env
```

---

## Exemple d’utilisation

Extraction des données de **1990 à 2024** pour : Sénégal, Togo, Bénin, Burkina Faso :

```python
import pandas as pd
import requests
from dotenv import load_dotenv
import os

# Charger la clé API depuis .env
load_dotenv()
api_key = os.getenv("HDRO_API_KEY")

# Fonctions
def get_indicators(apikey):
    url = f"https://hdrdata.org/api/Metadata/Indicators?apikey={apikey}"
    response = requests.get(url)
    response.raise_for_status()
    return pd.json_normalize(response.json())

def extraction_data_hdro(countries, years, apikey):
    url = "https://hdrdata.org/api/CompositeIndices/query"
    params = {
        "apikey": apikey,
        "countryOrAggregation": ",".join(countries),
        "year": ",".join(map(str, years)),
    }
    response = requests.get(url, params=params)
    response.raise_for_status()
    return pd.json_normalize(response.json())

# Utilisation
countries = ["SEN", "TGO", "BEN", "BFA"]
years = list(range(1990, 2025))

# Récupérer la liste des indicateurs
indicators_df = get_indicators(api_key)
indicators_df.to_csv("hdro_indicators.csv", index=False)

# Récupérer les données
df_hdro = extraction_data_hdro(countries, years, api_key)
df_hdro.to_csv("hdro_data.csv", index=False)
```

---

## Résultats attendus

1. **`hdro_indicators.csv`** → liste complète des indicateurs (code + description).
2. **`hdro_data.csv`** → données des pays Sénégal, Togo, Bénin, Burkina Faso de 1990 à 2024.

---

## GitLab / Collaboration

* `.env` est **ignoré** via `.gitignore`.
* Les membres clonant le dépôt doivent **créer leur propre `.env`** à partir de `.env.example`.
* Les CSV générés peuvent être ignorés ou versionnés selon le besoin.

---

## Améliorations possibles

* Ajouter une **visualisation automatique** (graphiques matplotlib/seaborn).
* Intégrer le pipeline dans un **dashboard interactif** (Streamlit, Dash).
* Stocker les données dans une **base SQL** pour des analyses plus complexes.
* Automatiser l’extraction régulière avec un **cron job / CI/CD**.
