import requests
import pandas as pd
from dotenv import load_dotenv
import os

# Charger le .env
load_dotenv()
api_key = os.getenv("HDRO_API_KEY")
# --------------------------
# Extraction des données HDRO
# --------------------------
def extraction_data_hdro(years, apikey):
    """
    Récupère toutes les données des indicateurs HDRO 
    pour une liste de pays et années données.
    Retourne un DataFrame pandas.
    """
    
    url = "https://hdrdata.org/api/CompositeIndices/query"

    params = {
        "apikey": apikey,
        # "countryOrAggregation": ",".join(countries),  Ex: "SEN,TGO,BEN,BFA"
        "year": ",".join(map(str, years)),           # Ex: "1990,1991,...,2024"
    }
    
    response = requests.get(url, params=params)
    
    if response.status_code == 200:
        data = response.json()
        df = pd.json_normalize(data)
        return df
    else:
        raise Exception(f"Erreur API ({response.status_code}): {response.text}")


# --------------------------
# Extraction de la liste des indicateurs
# --------------------------
def get_indicators(api_key):
    """
    Récupère la liste complète des indicateurs disponibles (code + description).
    Retourne un DataFrame pandas.
    """
    url = f"https://hdrdata.org/api/Metadata/Indicators?apikey={api_key}"
    response = requests.get(url)
    
    if response.status_code == 200:
        data = response.json()
        df_indicators = pd.json_normalize(data)
        return df_indicators
    else:
        raise Exception(f"Erreur API ({response.status_code}): {response.text}")


# --------------------------
# Utilisation
# --------------------------
if __name__ == "__main__":
    # #  Remplace par ta vraie clé API
    # api_key = 
    
    # Pays (codes ISO3)
    #countries = ["SEN", "TGO", "BEN", "BFA"]   Sénégal, Togo, Bénin, Burkina Faso
    
    # Années
    years = list(range(1951, 2025))  # 19951 → 2025 inclus
    
    # 1. Récupérer les indicateurs
    indicators_df = get_indicators(api_key)
    print(" Liste des indicateurs disponibles :")
    print(indicators_df.head(10))  # affiche un extrait
    indicators_df.to_csv("hdro_indicators2.csv", index=False)
    
    # 2. Récupérer les données
    df_hdro = extraction_data_hdro(years, api_key)
    print("\n Données extraites2 :")
    print(df_hdro.head())
    df_hdro.to_csv("hdro_data2.csv", index=False)
