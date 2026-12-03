import streamlit as st
import plotly.express as px
from extraer import extraer_sismos

st.set_page_config(page_title="Sismos del mundo", page_icon="🌍", layout="wide")

# ---------- Título y descripción ----------
st.title("🌍 Sismos del mundo en las últimas 24 horas")
st.write(
    "Dashboard con datos en vivo del USGS (Servicio Geológico de EE. UU.). "
    "Usa el filtro de la barra lateral para ver solo los sismos de cierta magnitud. "
    "Las horas están en UTC."
)

# ---------- Datos ----------
@st.cache_data(ttl=300)  # guarda los datos 5 minutos
def cargar_datos():
    return extraer_sismos()

if st.sidebar.button("🔄 Actualizar datos"):
    st.cache_data.clear()

df = cargar_datos()

# ---------- Filtro ----------
st.sidebar.header("Filtros")
mag_max = float(df["magnitud"].max())
mag_min = st.sidebar.slider(
    "Magnitud mínima", min_value=0.0, max_value=mag_max,
    value=min(2.5, mag_max), step=0.1,
)

filtrado = df[df["magnitud"] >= mag_min]
if filtrado.empty:
    st.warning("No hay sismos con esa magnitud. Baja el filtro.")
    st.stop()

# ---------- Resumen ----------
col1, col2, col3 = st.columns(3)
col1.metric("Sismos mostrados", len(filtrado))
col2.metric("Magnitud máxima", f"{filtrado['magnitud'].max():.1f}")
col3.metric("Profundidad promedio (km)", f"{filtrado['profundidad_km'].mean():.0f}")

# ---------- Gráficos (reaccionan al filtro) ----------
izq, der = st.columns(2)

with izq:
    por_hora = (
        filtrado.set_index("fecha_hora").resample("h").size().reset_index(name="cantidad")
    )
    fig1 = px.bar(
        por_hora, x="fecha_hora", y="cantidad",
        title="Cantidad de sismos por hora",
        labels={"fecha_hora": "Hora (UTC)", "cantidad": "Sismos"},
    )
    st.plotly_chart(fig1)

with der:
    fig2 = px.scatter(
        filtrado, x="profundidad_km", y="magnitud", hover_name="lugar",
        title="Magnitud vs. profundidad",
        labels={"profundidad_km": "Profundidad (km)", "magnitud": "Magnitud"},
    )
    st.plotly_chart(fig2)

# ---------- Tabla de detalle ----------
st.subheader("Detalle de los sismos")
st.dataframe(filtrado.sort_values("magnitud", ascending=False))

# ---------- Conclusión ----------
mas_fuerte = filtrado.loc[filtrado["magnitud"].idxmax()]
superficiales = (filtrado["profundidad_km"] < 70).mean() * 100

st.subheader("Conclusión")
st.write(
    f"En las últimas 24 horas hubo **{len(filtrado)}** sismos de magnitud "
    f"**{mag_min:.1f} o más**. El más fuerte fue de **{mas_fuerte['magnitud']:.1f}** "
    f"en *{mas_fuerte['lugar']}*. Además, el **{superficiales:.0f}%** ocurrió a menos "
    f"de 70 km de profundidad, es decir, cerca de la superficie."
)
