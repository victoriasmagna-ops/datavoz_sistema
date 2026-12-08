import pandas as pd
import os

os.makedirs("data/raw", exist_ok=True)

# 1. Encuestas telefónicas (incluye un duplicado y un nulo)
tel = pd.DataFrame({
    "id_encuesta": [101, 102, 102, 103],
    "rut_encuestado": ["12.345.678-9", "15.111.222-3", "15.111.222-3", "18.999.888-K"],
    "region": ["Metropolitana", "Valparaíso", "Valparaíso", "Biobío"],
    "edad": [34, 45, 45, None],
    "intencion_voto": ["Candidato A", "Candidato B", "Candidato B", "Indeciso"],
    "fuente": ["Teléfono"] * 4
})
tel.to_csv("data/raw/encuestas_telefono.csv", index=False)

# 2. Formularios web (incluye una edad inconsistente: 15 años no vota)
web = pd.DataFrame({
    "id_encuesta": [201, 202, 203],
    "rut_encuestado": ["19.222.333-4", "20.444.555-6", "14.777.888-1"],
    "region": ["Metropolitana", "Biobío", "Valparaíso"],
    "edad": [28, 15, 62],
    "intencion_voto": ["Candidato A", "Candidato C", "Candidato B"],
    "fuente": ["Web"] * 3
})
web.to_csv("data/raw/encuestas_web.csv", index=False)

# 3. Datos abiertos SERVEL (referencia de participación)
servel = pd.DataFrame({
    "region": ["Metropolitana", "Valparaíso", "Biobío"],
    "padron_electoral": [5800000, 1600000, 1300000]
})
servel.to_csv("data/raw/datos_servel.csv", index=False)

print("Archivos de prueba creados en data/raw/")

