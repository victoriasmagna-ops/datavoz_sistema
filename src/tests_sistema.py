import pandas as pd
import os
from src.procesamiento import validar_y_limpiar, consolidar_fuentes

def test_validacion_elimina_errores_y_anonimiza():
    """Prueba unitaria: verifica limpieza de duplicados, menores de edad y privacidad."""
    datos_prueba = pd.DataFrame({
        "id_encuesta": [1, 1, 2, 3],
        "rut_encuestado": ["11-1", "11-1", "22-2", "33-3"],
        "region": ["Metropolitana", "Metropolitana", "Biobío", "Valparaíso"],
        "edad": [25, 25, 16, None],  # 16 es menor de edad, None es nulo
        "intencion_voto": ["A", "A", "B", "C"]
    })
    
    resultado = validar_y_limpiar(datos_prueba)
    
    assert len(resultado) == 1  # Solo debe quedar el registro ID 1
    assert "rut_encuestado" not in resultado.columns  # Privacidad asegurada
    assert "id_anonimo" in resultado.columns

def test_integracion_consolidacion():
    """Prueba de integración: verifica que el flujo completo genere el archivo final."""
    df_final = consolidar_fuentes()
    assert os.path.exists("data/processed/base_consolidada.csv")
    assert "padron_electoral" in df_final.columns  # Verifica cruce con SERVEL
    assert len(df_final) > 0
    
