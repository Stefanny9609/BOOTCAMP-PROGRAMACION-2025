import pandas as pd  #importar libreria, debe estar instalada#

datos = pd.read_excel("estudiantes.xlsx")  #leer un archivo excel por medio de la libreria importada#
print(datos)

promedio = datos['EDAD'].mean()
desviacion = datos['EDAD'].std()
mediana = datos['EDAD'].median()

print ("El promedio es: ", promedio)
print ("La desviaciòn es: ", desviacion)
print ("La mediana es: ", mediana)

estadisticas = datos.describe()
print(estadisticas)


# mensaje="Bienvenidos al BootCamp"#
#print(mensaje)#

