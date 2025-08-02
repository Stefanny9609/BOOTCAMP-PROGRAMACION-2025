from flask import Flask, jsonify,request
from flask_cors import CORS
app = Flask(__name__)#Crear una aplicacion con flask que en algun momento se nombrara
CORS(app)
listaElemento=[]

@app.route('/mensaje',methods=['GET']) # metodo GET, yo soy quien recibe
def mensaje():
    return 'SEGURIDAD EN MI HOGAR'

@app.route('/listaElementos',methods=['GET'])
def listar():
    return jsonify(listaElemento)

@app.route('/agregarElemento',methods=['POST'])
def agregar():
    newspace = request.json.get('espacio')
    listaElemento.append(newspace)
    return 'Se agrego un nuevo espacio'

if __name__=='__main__':  # solo va una vez
    app.run(debug=True)
