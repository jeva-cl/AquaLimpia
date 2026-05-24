import pandas as pd

def cargar_dataset(ruta):
    df = pd.read_excel(ruta)
    return df

def obtener_estadisticas(df):
    return df.describe()

def verificar_dimensiones(df):
    return df.shape