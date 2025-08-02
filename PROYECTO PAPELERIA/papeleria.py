from flask import Flask, jsonify,request, render_template
from flask_cors import CORS
app = Flask(__name__)#Crear una aplicacion con flask que en algun momento se nombrara
CORS(app)
listaElemento=[]

#@app.route('/nombrePapeleria',methods=['GET']) # metodo GET, yo soy quien recibe
#def mensaje():
#    return 'Papelería S&J'

#@app.route('/listaElementos',methods=['GET'])
#def listar():
#    return jsonify(listaElemento)

#@app.route('/agregarElemento',methods=['POST'])
#def agregar():
#    newelement = request.json.get('elemento')
#    listaElemento.append(newelement)
#    return 'Se agrego un nuevo elemento'
@app.route('/inventario')
def inventario():
    return render_template('papeleriaApp.html')

if __name__=='__main__':  # solo va una vez
    app.run(debug=True)
