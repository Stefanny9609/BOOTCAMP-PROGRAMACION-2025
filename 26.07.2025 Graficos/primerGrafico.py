import matplotlib.pyplot as plt
import mysql.connector
import pandas as pd

db = mysql.connector.connect(  #usando la libreria nos vamos a conectar con:
    host="localhost",           #mi equipo      
    user="root",                #usuario raiz    
    password="1053587088Nobs@",     #contraseña que cree al instalar mySQL
    database="sabadoJulio"          #nombre base de datos a conectar    
)
cursor = db.cursor(dictionary=True) 
resultadoPersona = []
cursor.execute("SELECT * FROM persona")
resultadoPersona = cursor.fetchall()
print (resultadoPersona)
personas = pd.DataFrame(resultadoPersona)
print (personas)


plt.plot(personas['nombre'],personas['edad'])
plt.title("Edades por persona base de datos")
plt.show()

nombre=["Jorge","Ana","Luis"]
edad=[31,26,37]

plt.plot(nombre,edad)
plt.title("EDADES POR PERSONA")
plt.show()

plt.bar(nombre,edad)
plt.title("EDADES POR PERSONA")
plt.xlabel("Nombre")
plt.ylabel("Edad")
plt.show()

plt.scatter(nombre,edad)
plt.title("GRAFICO DE DISPERSIÒN-EDADES POR PERSONA")
plt.xlabel("Nombre")
plt.ylabel("Edad")
plt.show()

#Ventas por mes

labels = ["Marzo","Abril","Mayo","Junio"]
sizes = [23,56,12,32]
plt.pie(sizes,labels = labels, autopct='%1.1f%%',startangle=90)
plt.title("GRAFICO DE VENTAS POR MES")
plt.show()




conocimientos=["Neumatica e hidraulica","Control y automatizacion","Lectura e interpretacion de planos","Tecnologia e informatica"]
porcentaje=[39,39,33,17]

plt.plot(conocimientos,porcentaje)
plt.title("CONOCIMIENTOS TECNICOS MAS MENCIONADOS")
plt.xlabel("CONOCIMIENTOS")
plt.ylabel("PORCENTAJE")
plt.show()

plt.bar(conocimientos,porcentaje)
plt.title("CONOCIMIENTOS TECNICOS MAS MENCIONADOS")
plt.xlabel("CONOCIMIENTOS")
plt.ylabel("PORCENTAJE")
plt.show()

plt.scatter(conocimientos,porcentaje)
plt.title("CONOCIMIENTOS TECNICOS MAS MENCIONADOS")
plt.xlabel("CONOCIMIENTOS")
plt.ylabel("PORCENTAJE")
plt.show()

plt.pie(porcentaje,labels = conocimientos, autopct='%1.1f%%',startangle=90)
plt.title("CONOCIMIENTOS TECNICOS MAS MENCIONADOS")
plt.show()
