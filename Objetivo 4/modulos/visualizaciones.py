import matplotlib.pyplot as plt

def grafico_dbo(df):
    plt.figure(figsize=(8,5))
    plt.hist(df["DBO_salida_mg_L"])
    plt.title("Distribución DBO salida")
    plt.xlabel("DBO salida")
    plt.ylabel("Frecuencia")
    plt.show()