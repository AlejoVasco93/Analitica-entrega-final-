# -*- coding: utf-8 -*-
import pandas as pd
import requests

API_BASE = "http://localhost:8082"

def consumir_api_oficinas():
    print(f"\n--- Consumo API: oficinas ---")
    url = f"{API_BASE}/oficinas"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        if isinstance(data, dict) and "data" in data:
            data = data["data"]
        df = pd.DataFrame(data)
        print(f"[OK] Extraidos {len(df)} registros de oficinas.")
        return df
    except Exception as e:
        print(f"[ERROR] API oficinas: {e}")
        return pd.DataFrame()
