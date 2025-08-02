import pandas as pd

#Vamos a crear una variable que almacene los numeros del 1-5

numeros=[1,2,3,4,5]
print(numeros)

def multiplicarNumeroPorDos(listaNumeros):
	for numero in listaNumeros:
		print(numero*2)


diasSemana=["Lunes","Martes","Miercoles","Jueves","Viernes","Sabado","Domingo"]

def leerDiasSemana(Semana):
	for dia in Semana:
		if dia == "Sabado":
			print("Es fin de semana, el dia actual es: ",dia)
		elif dia == "Domingo":
			print("Es fin de semana, el dia actual es: ",dia)
		else: 
			print("El dia actual es: ", dia)

def dividirNumeroEnDos(listaNumeros):
	for num in listaNumeros:
		if num < 2:
			print(num/2)
		else:
			print(num)

meses=["Enero","Febrero","Marzo","Abril","Mayo","Junio","Julio","Agosto","Septiembre","Octubre","Noviembre","Diciembre"]

def leerMeses(mes):
	for meses in mes:
		if meses == "Enero":
			print("El mes de ",meses,"es inicio de año")
		elif meses == "Junio":
			print("El mes de ",meses,"es mitad de año")
		elif meses == "Diciembre":
			print("El mes de ",meses,"es final de año")
		else:
			print ("Mes del año es: ", meses)

while True:
	print("Bienvenido Usuario")
	print("1. Multiplicar Numero por dos.")
	print("2. Leer dias de la semana.")
	print("3. Dividir numero en 2.")
	print("4. Leer meses del año.")
	print("5. Agregar un elemento a la lista de numeros.")
	print("6. Eliminar dia de la semana.")

	print("7. Salir.")

	opcion = input("Seleccione opcion: ")

	if opcion=="1":
		multiplicarNumeroPorDos(numeros)
	elif opcion=="2":
		leerDiasSemana(diasSemana)
	elif opcion=="3":
		dividirNumeroEnDos(numeros)
	elif opcion=="4":
		leerMeses(meses)
	elif opcion == "5":
		numIngresado = int(input("Ingrese el numero para agregar a la lista: "))
		numeros.append(numIngresado)
		print(numeros)
	elif opcion == "6":
		diaIngresado = input("Ingrese el dia para remover a la lista: ")
		diasSemana.remove(diaIngresado)
		print(diasSemana)
	elif opcion=="7":
		print("Gracias")
		break
	else:
		print("Opcion incorrecta, seleccione una opcion valida")

estudiantes = [{'Nombre': 'Jorge', 'Edad': 31, 'Genero': 'M'},
			  {'Nombre': 'Ana', 'Edad': 27, 'Genero': 'F'},
			  {'Nombre': 'Alejandra', 'Edad': 30, 'Genero': 'F'}]

print(estudiantes)
conjDatos = pd.DataFrame(estudiantes)
print(conjDatos)

estudiantes2 = {"Nombre": ['Jorge','Ana','Alejandra'],"Edad": [31,27,30],"Genero":['M','F','F']}

print(estudiantes2)
conjuntoDatos = pd.DataFrame(estudiantes2)
print(conjuntoDatos)

promedioEdad = conjuntoDatos["Edad"].mean()
print("El promedio de las edades es: ", promedioEdad)
# pd.to_excel(conjuntoDatos)
conjuntoDatos.to_excel("data frame_desde python.xlsx") #Convertir un archivo los datos obtenidos a un excel
