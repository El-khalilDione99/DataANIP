import requests
import pandas as pd
from dotenv import load_dotenv
import os

# Charger le .env
load_dotenv()
api_key = os.getenv("HDRO_API_KEY")
# --------------------------
# Extraction HDRO
# --------------------------
def extraction_data_hdro(countries, years, apikey):
    """
    Récupère toutes les données des indicateurs HDRO pour une liste de pays et années données.
    Retourne un DataFrame pandas.
    """
    
    url = "https://hdrdata.org/api/CompositeIndices/query"
    
    params = {
        "apikey": apikey,
        "countryOrAggregation": ",".join(countries),  # Ex: "SEN,TGO,BEN,BFA"
        "year": ",".join(map(str, years)),           # Ex: "1990,1991,...,2024"
        # Pas besoin de mettre "indicator", on récupère tout si on le laisse vide
    }
    
    response = requests.get(url, params=params)
    
    if response.status_code == 200:
        data = response.json()
        df = pd.json_normalize(data)
        return df
    else:
        raise Exception(f"Erreur API ({response.status_code}): {response.text}")


# --------------------------
# Utilisation
# --------------------------
if __name__ == "__main__":
    # Clé API (remplace par ta vraie clé reçue par email)
    api_key = "TA_CLE_API"
    
    # Pays (codes ISO3)
    countries = ["SEN", "TGO", "BEN", "BFA"]  # Sénégal, Togo, Bénin, Burkina Faso
    
    # Années
    years = list(range(1990, 2025))  # 1990 → 2024 inclus
    
    # Extraction
    df_hdro = extraction_data_hdro(countries, years, api_key)
    
    # Aperçu
    print(df_hdro.head())
    
    # Sauvegarde en CSV
    df_hdro.to_csv("hdro_data.csv", index=False)
