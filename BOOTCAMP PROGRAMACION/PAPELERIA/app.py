import mysql.connector
from flask import Flask, render_template,jsonify,request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)
resultadosVentas=[]
resultElement=[]
db = mysql.connector.connect(
    host="localhost",
    user="root",           
    password="1053587088Nobs@",     
    database="Papeleria" 
)
cursor = db.cursor(dictionary=True)

@app.route('/inicio')
def inicio():
    return render_template('inicio.html')

@app.route('/inventario',methods=['GET'])
def inventario():
    cursor.execute("SELECT * FROM inventario")
    resultados = cursor.fetchall()
    return resultados 

@app.route('/añadirInventario',methods=['POST'])
def añadirinventario():
    nuevoElemento = request.json.get('inventario')
    resultElement.append(nuevoElemento)
    cursor.execute("INSERT INTO inventario(codigo,Nombre_elemento,precio_unitario,cantidad_exis) VALUES (%s,%s,%s,%s)",
    (nuevoElemento['codigo'],nuevoElemento['Nombre_elemento'],nuevoElemento['precio_unitario'],nuevoElemento['cantidad_exis']))
    db.commit()
    return 'Se agrego nuevo elemento'
  
@app.route('/datosInventario')
def datos_inventario():
    return render_template('inventario.html')

@app.route('/ventas',methods=['GET'])
def ver_Ventas():
    cursor.execute("SELECT * FROM ventas")
    resultadosVentas = cursor.fetchall()
    return resultadosVentas 

@app.route('/añadirVentas',methods=['POST'])
def añadir_ventas():
    nuevaVenta = request.json.get('ventas')
    resultadosVentas.append(nuevaVenta)
    cursor.execute("INSERT INTO ventas (cod, Nombre, cantidad,precio_uni,precio_total) VALUES(%s,%s,%s,%s,%s)",
    (nuevaVenta['cod'],nuevaVenta['Nombre'],nuevaVenta['cantidad'],nuevaVenta['precio_uni'],nuevaVenta['precio_total']))
    db.commit()
    return 'Se agrego una venta'
    
@app.route('/datosVentas')
def ver_ventas():
    return render_template('ventas.html')

@app.route('/facturacion')
def factura():
    return render_template('facturacion.html')

    
if __name__ == '__main__':
    app.run(debug=True)