import streamlit as st
import pandas as pd
import plotly.express as px
from src.procesamiento import consolidar_fuentes

st.set_page_config(page_title="DataVoz - Análisis Electoral", layout="wide")

st.title("Sistema Analítico Electoral - DataVoz Consultores")
st.markdown("Panel unificado con validación automática, anonimización de datos y trazabilidad.")

# Botón para ejecutar el pipeline en vivo
if st.sidebar.button("Actualizar y Consolidar Datos"):
    df = consolidar_fuentes()
    st.sidebar.success("Datos consolidados y auditados.")
else:
    try:
        df = pd.read_csv("data/processed/base_consolidada.csv")
    except FileNotFoundError:
        df = consolidar_fuentes()

# Filtros laterales
st.sidebar.header("Filtros")
regiones = st.sidebar.multiselect(
    "Selecciona Región:",
    options=df["region"].unique(),
    default=df["region"].unique()
)

rango_edad = st.sidebar.slider(
    "Rango de Edad:",
    int(df["edad"].min()), int(df["edad"].max()),
    (int(df["edad"].min()), int(df["edad"].max()))
)

df_filtrado = df[(df["region"].isin(regiones)) & (df["edad"].between(rango_edad[0], rango_edad[1]))]

# Métricas principales (KPIs)
col1, col2, col3 = st.columns(3)
col1.metric("Encuestas Válidas", len(df_filtrado))
col2.metric("Regiones Analizadas", df_filtrado["region"].nunique())
col3.metric("Edad Promedio", f"{df_filtrado['edad'].mean():.1f} años" if len(df_filtrado) > 0 else "N/A")

# Gráficos
col_graf1, col_graf2 = st.columns(2)

with col_graf1:
    st.subheader("Intención de Voto")
    fig_voto = px.bar(
        df_filtrado["intencion_voto"].value_counts().reset_index(),
        x="intencion_voto", y="count",
        labels={"intencion_voto": "Opción", "count": "Votos"},
        color="intencion_voto"
    )
    st.plotly_chart(fig_voto, use_container_width=True)

with col_graf2:
    st.subheader("Distribución por Región y Fuente")
    fig_reg = px.histogram(df_filtrado, x="region", color="fuente", barmode="group")
    st.plotly_chart(fig_reg, use_container_width=True)

# Tabla de auditoría (sin datos sensibles)
st.subheader("Vista de Datos Consolidados (Anonimizados)")
st.dataframe(df_filtrado)

