import pandas as pd  #importar libreria, debe estar instalada

datos = pd.read_excel("proyecto.xlsx")  #leer un archivo excel por medio de la libreria importada

def mostrarDatos(x):
 print(x)

def estadisticaCantidadInstalar(datosExcel):
	promedio = datosExcel['CANTIDAD'].mean()
	desviacion = datosExcel['CANTIDAD'].std()
	mediana = datosExcel['CANTIDAD'].median()
	print ("El promedio de cantidad a instalar es: ", promedio)
	print ("La desviaciòn de cantidad a instalar es: ", desviacion)
	print ("La mediana de cantidad a instalar es: ", mediana)
	

def estadisticasTotal(datosExcel):
	promedio = datosExcel['COSTO TOTAL'].mean()
	desviacion = datosExcel['COSTO TOTAL'].std()
	mediana = datosExcel['COSTO TOTAL'].median()
	print ("El promedio del costo total es: ", promedio)
	print ("La desviaciòn del costo total es: ", desviacion)
	print ("La mediana del costo total es: ", mediana)
	
	
mostrarDatos(datos)
print("Resultados: ")
estadisticaCantidadInstalar(datos)
estadisticasTotal(datos)

#estadisticas = datos.describe()
#print(estadisticas)