# -*- coding: utf-8 -*-
import os

API_BASE = 'http://localhost:8082'

base_dir = r'C:\Users\developers\Documents\CESDE\BACKEND2\trustgoact_dbdos\Proyecto_TrustGO (2)\Proyecto_TrustGO\NT_SABADOS2_TRUSGO\notebook'

def create_consumo(endpoint, name):
    content = f'''# -*- coding: utf-8 -*-
import pandas as pd
import requests

API_BASE = "http://localhost:8082"

def consumir_api_{endpoint}():
    print(f"\\n--- Consumo API: {endpoint} ---")
    url = f"{{API_BASE}}/{endpoint}"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        if isinstance(data, dict) and "data" in data:
            data = data["data"]
        df = pd.DataFrame(data)
        print(f"[OK] Extraidos {{len(df)}} registros de {endpoint}.")
        return df
    except Exception as e:
        print(f"[ERROR] API {endpoint}: {{e}}")
        return pd.DataFrame()
'''
    with open(os.path.join(base_dir, name), 'w', encoding='utf-8') as f:
        f.write(content)

create_consumo('oficinas', 'consumoTablaOficinas.py')
create_consumo('casamatriz', 'consumoTablaCasaMatriz.py')
create_consumo('colaboradores', 'consumoTablaColaboradores.py')
create_consumo('sucursalcliente', 'consumoTSucursal_Cliente.py')

def create_transformacion(name):
    content = f'''# -*- coding: utf-8 -*-
import pandas as pd

def transformar_datos(df):
    # Lógica de transformación adicional (placeholder)
    return df
'''
    with open(os.path.join(base_dir, name), 'w', encoding='utf-8') as f:
        f.write(content)

create_transformacion('trasformacionTablaoficinas.py')
create_transformacion('trasformacionTablaCasaMatriz.py')
create_transformacion('trasformacionTablaColaboradores.py')
create_transformacion('trasformacionTSucursal_Cliente.py')

print('Archivos creados correctamente')
