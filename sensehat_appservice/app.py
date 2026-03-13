# Importar las librerías necesarias
from flask import Flask, render_template, request, Response
from azure.cosmos import CosmosClient
import json

# Inicializar la aplicación Flask
app = Flask(__name__)

# Crear el cliente de Cosmos DB con la cadena de conexión
connection_string = "YOUR_COSMOS_DB_CONNECTION_STRING"
client = CosmosClient.from_connection_string(connection_string)

# Crear la base de datos y el contenedor si no existen
database_name = "mibd"
container_name = "micontenedor"
database = client.get_database_client(database_name)
container = database.get_container_client(container_name)
 

@app.route('/list_jinja')
def list_jinja():
    query = "SELECT * FROM c ORDER BY c._ts DESC OFFSET 0 LIMIT 100"    
    items = list(container.query_items(
        query=query,
        enable_cross_partition_query=True
    ))

    return render_template('db.html', readings = items)


@app.route('/list_jquery')
def list_jquery():
    query = "SELECT * FROM c ORDER BY c._ts DESC OFFSET 0 LIMIT 100"    
    items = list(container.query_items(
        query=query,
        enable_cross_partition_query=True
    ))

    return render_template('db_jquery.html', readings = items)



# Definir una ruta para la aplicación Flask
@app.route("/")
def index():
    # Consultar todos los documentos del contenedor
    # OFFSET is required with LIMIT
    query = "SELECT * FROM c ORDER BY c._ts DESC OFFSET 0 LIMIT 10"    
    items = list(container.query_items(
        query=query,
        enable_cross_partition_query=True
    ))

    result=""
    for i in items:        
        item=i['Body']
        result+=str(item['when'])+" "+str(item['temperature'])+" "+str(item['pressure'])+" "+str(item['humidity'])+"\n"

    return Response(str(result), mimetype='text/plain')

# Ejecutar la aplicación Flask
if __name__ == "__main__":
    app.run(host='127.0.0.1', port=8080, debug=True)
