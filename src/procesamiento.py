import pandas as pd
import hashlib
import logging
import os

os.makedirs("logs", exist_ok=True)
os.makedirs("data/processed", exist_ok=True)

# Configuración de trazabilidad (Auditoría)
logging.basicConfig(
    filename="logs/auditoria.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def anonimizar_dato(valor):
    """Aplica hash SHA-256 para proteger la privacidad del encuestado."""
    return hashlib.sha256(str(valor).encode()).hexdigest()[:12]

def validar_y_limpiar(df):
    """Elimina duplicados, nulos e inconsistencias de edad (<18 o >110)."""
    inicial = len(df)
    
    # 1. Eliminar duplicados exactos por ID
    df = df.drop_duplicates(subset=["id_encuesta"])
    
    # 2. Eliminar respuestas incompletas (nulos)
    df = df.dropna(subset=["region", "edad", "intencion_voto"])
    
    # 3. Validar edad legal para votar en Chile (>= 18 y <= 110)
    df = df[(df["edad"] >= 18) & (df["edad"] <= 110)].copy()
    
    # 4. Privacidad: anonimizar RUT y eliminar dato sensible original
    if "rut_encuestado" in df.columns:
        df["id_anonimo"] = df["rut_encuestado"].apply(anonimizar_dato)
        df = df.drop(columns=["rut_encuestado"])
        
    final = len(df)
    logging.info(f"Limpieza completada: {inicial} registros iniciales -> {final} válidos.")
    return df

def consolidar_fuentes():
    def consolidar_fuentes():
        pass
    """Une las encuestas y cruza con los datos del SERVEL."""
    tel = pd.read_csv("data/raw/encuestas_telefono.csv")
    web = pd.read_csv("data/raw/encuestas_web.csv")
    servel = pd.read_csv("data/raw/datos_servel.csv")
    
    # Consolidar encuestas
    df_total = pd.concat([tel, web], ignore_index=True)
    df_limpio = validar_y_limpiar(df_total)
    
    # Cruzar con padrón del SERVEL
    df_final = pd.merge(df_limpio, servel, on="region", how="left")
    
    ruta_salida = "data/processed/base_consolidada.csv"
    df_final.to_csv(ruta_salida, index=False)
    logging.info(f"Base consolidada guardada en {ruta_salida}")
    return df_final

if __name__ == "__main__":
    consolidar_fuentes()

