import pandas as pd  #importar libreria, debe estar instalada#

datos = pd.read_excel("proyecto.xlsx")  #leer un archivo excel por medio de la libreria importada#
def mostrarDatos(x):
 print(x)
 
def cuadrado(num):
 print(num, "al cuadrado es: ",num*num)

mensajePrueba = "Prueba funcion"
numero = 8

mostrarDatos(datos)
mostrarDatos(mensajePrueba)
mostrarDatos(numero)

cuadrado(5)
cuadrado(7)
cuadrado(15)



def nummenosdos(num):
	print("la resta de ",num, "menos 2 es: ",num-2)

nummenosdos(5)
nummenosdos(8)
nummenosdos(10)



def hallarestadistica(datosExcel):
	promedio = datosExcel['CANTIDAD A INSTALAR'].mean()
	desviacion = datosExcel['CANTIDAD A INSTALAR'].std()
	mediana = datosExcel['CANTIDAD A INSTALAR'].median()
	print ("El promedio es: ", promedio)
	print ("La desviaciòn es: ", desviacion)
	print ("La mediana es: ", mediana)

print("Resultados: ")
hallarestadistica(datos)

#estadisticas = datos.describe()
#print(estadisticas)