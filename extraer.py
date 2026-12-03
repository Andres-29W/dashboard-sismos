import requests
import pandas as pd

URL = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_day.geojson"


def extraer_sismos():
    """Consulta la API del USGS y devuelve un DataFrame con los sismos de las últimas 24 h."""
    try:
        respuesta = requests.get(URL, timeout=10)  # espera máximo 10 s
        respuesta.raise_for_status()               # error si el código no es 200
        datos = respuesta.json()                   # convierte el JSON en dict de Python
    except requests.exceptions.RequestException as error:
        print(f"No se pudo consultar la API: {error}")
        return pd.DataFrame()                      # DataFrame vacío en vez de que truene

    filas = []
    for sismo in datos["features"]:
        lon, lat, profundidad = sismo["geometry"]["coordinates"]
        filas.append({
            "fecha_hora": sismo["properties"]["time"],
            "lugar": sismo["properties"]["place"],
            "magnitud": sismo["properties"]["mag"],
            "profundidad_km": profundidad,
            "latitud": lat,
            "longitud": lon,
            "tipo": sismo["properties"]["type"],
        })

    df = pd.DataFrame(filas)
    df["fecha_hora"] = pd.to_datetime(df["fecha_hora"], unit="ms")  # milisegundos a fecha
    return df


if __name__ == "__main__":
    df = extraer_sismos()
    print("Filas y columnas:", df.shape)
    print(df.head())
    print(df.describe())
    print("Valores nulos:\n", df.isna().sum())