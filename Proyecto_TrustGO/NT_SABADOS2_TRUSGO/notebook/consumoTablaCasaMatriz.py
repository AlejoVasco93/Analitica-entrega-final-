# -*- coding: utf-8 -*-
import pandas as pd
import requests

API_BASE = "http://localhost:8082"

def consumir_api_casamatriz():
    print(f"\n--- Consumo API: casamatriz ---")
    url = f"{API_BASE}/casamatriz"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        if isinstance(data, dict) and "data" in data:
            data = data["data"]
        df = pd.DataFrame(data)
        print(f"[OK] Extraidos {len(df)} registros de casamatriz.")
        return df
    except Exception as e:
        print(f"[ERROR] API casamatriz: {e}")
        return pd.DataFrame()
