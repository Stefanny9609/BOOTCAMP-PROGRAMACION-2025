import mysql.connector  #importar libreria

db = mysql.connector.connect(  #usando la libreria nos vamos a conectar con:
    host="localhost",           #mi equipo      
    user="root",                #usuario raiz    
    password="1053587088Nobs@",     #contraseña que cree al instalar mySQL
    database="sabadoJulio"          #nombre base de datos a conectar    
)
cursor = db.cursor()    # permite ejecutar consultas

query = "SELECT * FROM persona"

try:
    cursor.execute(query)
    resultados = cursor.fetchall()   #fetch-apuntamos a registro, en este caso todos los registros
    print("Datos de la tabla estudiantes:") 
    for persona in resultados:
        print(persona)

except mysql.connector.Error as err:
    print(f"Error: {err}")

finally:
    cursor.close()
    db.close()



