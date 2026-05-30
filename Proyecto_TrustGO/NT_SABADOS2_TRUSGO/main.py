import sys
import os
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
os.makedirs(DATA_DIR, exist_ok=True)

# --- 1. Importaciones Oficinas ---
from utils.tablaOficinas import simular_oficinas as consumir_servicios_oficinas
from notebook.limpiezatablaoficinas import limpiar_datos_oficinas
from notebook.descripcionOficinas import describir_datos as describir_datos_oficinas
from notebook.trasformacionTablaoficinas import transformar_datos as transformar_datos_oficinas

# --- 2. Importaciones Casa Matriz ---
from utils.simulador_Casa_Matriz import cargar_simulacion_casa_matriz as consumir_servicios_casamatriz
from notebook.limpiezaTablaCasaMatriz import limpieza_datos as limpiar_datos_casamatriz
from notebook.descripcionTablaCasaMatriz import describir_datos as describir_datos_casamatriz
from notebook.trasformacionTablaCasaMatriz import transformar_datos as transformar_datos_casamatriz

# --- 3. Importaciones Colaboradores ---
from utils.tablaColaboradores import generar_colaboradores as consumir_servicios_colaboradores
from notebook.limpiezaTablaColaboradores import limpiar_datos as limpiar_datos_colaboradores
from notebook.descripcionTablaColaboradores import describir_datos as describir_datos_colaboradores
from notebook.trasformacionTablaColaboradores import transformar_datos as transformar_datos_colaboradores

# --- 4. Importaciones Sucursal Cliente ---
from utils.sucursal_cliente import generar_sucursal_cliente as consumir_servicios_sucursal
from notebook.limpiezaTSucursal_Cliente import limpiar_datos as limpiar_datos_sucursal
from notebook.descripcionTSucursal_Cliente import describir_datos as describir_datos_sucursal
from notebook.trasformacionTSucursal_Cliente import transformar_datos as transformar_datos_sucursal

# --- 5. Importacion Graficacion ---
import notebook.graficacion as graficacion
FRONTEND_PUBLIC_DIR = r"C:\Users\developers\Documents\CESDE\BACKEND2\trustdoact_db\TrustGOAct\TrustGO\TrustgoForntEnd\public\graficas"

if __name__ == "__main__":
    
    print("========================================")
    print(" TABLA OFICINAS ")
    print("========================================")
    datos_tabla_oficinas = consumir_servicios_oficinas(100)
    data_frame_oficinas = pd.DataFrame(datos_tabla_oficinas)
    try:
        data_frame_oficinas_limpio = limpiar_datos_oficinas(data_frame_oficinas)
    except Exception:
        data_frame_oficinas_limpio = data_frame_oficinas
    try:
        describir_datos_oficinas(data_frame_oficinas_limpio)
    except Exception:
        pass
    agrupacion1_oficinas = transformar_datos_oficinas(data_frame_oficinas_limpio)


    print("\n========================================")
    print(" TABLA CASA MATRIZ ")
    print("========================================")
    datos_tabla_casamatriz = consumir_servicios_casamatriz(100)
    data_frame_casamatriz = pd.DataFrame(datos_tabla_casamatriz)
    try:
        data_frame_casamatriz_limpio = limpiar_datos_casamatriz(data_frame_casamatriz)
    except Exception:
        data_frame_casamatriz_limpio = data_frame_casamatriz
    try:
        describir_datos_casamatriz(data_frame_casamatriz_limpio)
    except Exception:
        pass
    agrupacion1_casamatriz = transformar_datos_casamatriz(data_frame_casamatriz_limpio)


    print("\n========================================")
    print(" TABLA COLABORADORES ")
    print("========================================")
    datos_tabla_colaboradores = consumir_servicios_colaboradores(100)
    data_frame_colaboradores = pd.DataFrame(datos_tabla_colaboradores)
    try:
        data_frame_colaboradores_limpio = limpiar_datos_colaboradores(data_frame_colaboradores)
    except Exception:
        data_frame_colaboradores_limpio = data_frame_colaboradores
    try:
        describir_datos_colaboradores(data_frame_colaboradores_limpio)
    except Exception:
        pass
    agrupacion1_colaboradores = transformar_datos_colaboradores(data_frame_colaboradores_limpio)


    print("\n========================================")
    print(" TABLA SUCURSAL CLIENTE ")
    print("========================================")
    datos_tabla_sucursal = consumir_servicios_sucursal(100)
    data_frame_sucursal = pd.DataFrame(datos_tabla_sucursal)
    try:
        data_frame_sucursal_limpio = limpiar_datos_sucursal(data_frame_sucursal)
    except Exception:
        data_frame_sucursal_limpio = data_frame_sucursal
    try:
        describir_datos_sucursal(data_frame_sucursal_limpio)
    except Exception:
        pass
    agrupacion1_sucursal = transformar_datos_sucursal(data_frame_sucursal_limpio)


    print("\n========================================")
    print(" GENERANDO GRÁFICAS ESTADÍSTICAS ")
    print("========================================")
    graficacion.generar_graficas_4_tablas(
        df_oficinas=agrupacion1_oficinas,
        df_casamatriz=agrupacion1_casamatriz,
        df_colaboradores=agrupacion1_colaboradores,
        df_sucursal=agrupacion1_sucursal,
        out_dir=FRONTEND_PUBLIC_DIR
    )
    print(f"PROCESO FINALIZADO CON ÉXITO. Gráficas en {FRONTEND_PUBLIC_DIR}")
