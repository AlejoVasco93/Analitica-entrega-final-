import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def generar_graficas_4_tablas(
    df_oficinas, df_casamatriz, df_colaboradores, df_sucursal, out_dir
):
    os.makedirs(out_dir, exist_ok=True)
    sns.set_theme(style="whitegrid")

    # 1. Gráfico de Barras: Top Departamentos/Ciudades Oficinas
    if not df_oficinas.empty:
        col = (
            "departamento"
            if "departamento" in df_oficinas.columns
            else ("ciudad" if "ciudad" in df_oficinas.columns else None)
        )
        if col:
            plt.figure(figsize=(10, 6))
            top_dept = df_oficinas[col].value_counts().head(10)
            sns.barplot(x=top_dept.values, y=top_dept.index, palette="viridis")
            plt.title(f"Top 10 {col.capitalize()}s con más Oficinas")
            plt.xlabel("Cantidad")
            plt.ylabel(col.capitalize())
            plt.tight_layout()
            plt.savefig(os.path.join(out_dir, "oficinas_top_barras.png"))
            plt.close()

    # 2. Gráfico de Barras: Tipos de Casa Matriz
    if not df_casamatriz.empty and "tipo" in df_casamatriz.columns:
        plt.figure(figsize=(6, 4))
        sns.countplot(data=df_casamatriz, x="tipo", palette="coolwarm")
        plt.title("Distribución por Tipo de Casa Matriz")
        plt.xlabel("Tipo")
        plt.ylabel("Cantidad")
        plt.tight_layout()
        plt.savefig(os.path.join(out_dir, "casamatriz_tipo_barras.png"))
        plt.close()

    # 3. Gráfico de Barras: Roles de Colaboradores
    if not df_colaboradores.empty and "cargo" in df_colaboradores.columns:
        plt.figure(figsize=(8, 5))
        sns.countplot(data=df_colaboradores, y="cargo", palette="Set2")
        plt.title("Distribución de Cargos de Colaboradores")
        plt.xlabel("Cantidad")
        plt.ylabel("Cargo")
        plt.tight_layout()
        plt.savefig(os.path.join(out_dir, "colaboradores_cargos_barras.png"))
        plt.close()

    # 4. Gráfico de Pastel: Sucursal Cliente Activas
    if not df_sucursal.empty and "activo" in df_sucursal.columns:
        plt.figure(figsize=(6, 6))
        conteo_activos = df_sucursal["activo"].value_counts()
        plt.pie(
            conteo_activos,
            labels=conteo_activos.index,
            autopct="%1.1f%%",
            startangle=140,
            colors=sns.color_palette("pastel"),
        )
        plt.title("Proporción de Sucursales de Cliente Activas")
        plt.tight_layout()
        plt.savefig(os.path.join(out_dir, "sucursalcliente_activos_pastel.png"))
        plt.close()

    print(f"[OK] Gráficas generadas exitosamente en {out_dir}")
