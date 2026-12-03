# Dashboard de sismos en vivo

Dashboard interactivo hecho con Streamlit que muestra los sismos ocurridos en el mundo en las últimas 24 horas.

## Documentación de la API

- Feeds GeoJSON (el que usa el dashboard): https://earthquake.usgs.gov/earthquakes/feed/v1.0/geojson.php
- Descripción de los campos de los datos: https://earthquake.usgs.gov/data/comcat/event-fields.php
- API de consultas personalizadas (otras fechas o regiones): https://earthquake.usgs.gov/fdsnws/event/1/docs.html
- Recursos para desarrolladores: https://earthquake.usgs.gov/data/software/

## API utilizada

- **Nombre:** USGS Earthquake Hazards Program (feed de sismos de las últimas 24 horas)
- **URL:** https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_day.geojson
- No requiere llave. Los datos se consultan en vivo con `requests` cada vez que se abre el dashboard (se guardan 5 minutos con `st.cache_data`).

## Qué muestra

- Filtro de magnitud mínima en la barra lateral.
- Métricas de resumen, gráfico de sismos por hora, gráfico de magnitud vs. profundidad y tabla de detalle.
- Una conclusión que se calcula con los datos filtrados.

## Cómo correrlo

1. Instalar las dependencias:

   ```bash
   pip install -r requirements.txt
   ```

2. Ejecutar el dashboard:

   ```bash
   streamlit run dashboard.py
   ```

3. Abrir http://localhost:8501 en el navegador.

## Archivos

- `extraer.py`: consulta la API y devuelve un DataFrame de pandas.
- `dashboard.py`: la app de Streamlit.

## Captura

![Dashboard](c:\Users\oscar\OneDrive\Imágenes\Screenshots\captura.png)