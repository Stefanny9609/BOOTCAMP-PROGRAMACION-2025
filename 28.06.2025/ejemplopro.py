import pandas as pd
 
print("Bienvenido Usuario")

Tabla1 = pd.read_excel("Proyecto_Domotica_COP.xlsx", sheet_name = 0)
print(Tabla1)

datos = pd.read_excel("Proyecto_Domotica_COP.xlsx", sheet_name = 1)


def seleccionarArea(tabla):
    area=input("Seleccione el area a revisar: ")
    print(tabla[area])

def promedioConsumo(tabla):
    promedio = tabla.mean()
    print("El promedio de consumo energetico es de: ", promedio)

def costoAproximado(tabla):
    costo = tabla.sum()
    print("El costo total aproximado es de: ", costo)

def mayorFrecuenciaUso(tabla):
    mayor = tabla.max()
    print("La mayor frecuencia de uso es de: ", mayor)

def menorFrecuenciaUso(tabla):
    menor = tabla.min()
    print("La menor frecuencia de uso es de: ", menor)

while True:

    print("1. Ingresar area y mostrar informacion.")
    print("2. Calcular promedio de consumo energetico.")
    print("3. Costo total aproximado.")
    print("4. Mayor frecuencia de uso.")
    print("5. Menor frecueencia de uso. ")
    print("6. Salir")

    opc = input("Seleccione una opcion: ")
    if opc == "1":
        seleccionarArea(datos)
    elif opc == "2":
        promedioConsumo(Tabla1["Consumo (W)"])
    elif opc == "3":
        costoAproximado(Tabla1["Costo Aproximado (COP)"])
    elif opc == "4":
        mayorFrecuenciaUso(Tabla1["Frecuencia de Uso Diario"])
    elif opc == "5":
        menorFrecuenciaUso(Tabla1["Frecuencia de Uso Diario"])
    elif opc =="6":
        break
    else: 
        print("Opcion incorrecta, seleccione una opcion valida")


