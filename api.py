from flask import Flask, jsonify, request
# cria uma instancia que sera o WSGI
app = Flask(__name__)

items = [
    {'id':1, 'name':'Item 1', 'description':'This is Item 1'},
    {'id':2, 'name':'Item 2', 'description':'This is Item 2'},
    {'id':3, 'name':'Item 3', 'description':'This is Item 3'}
]

@app.route("/") # pagina principal
def home():
    return "Welcome TO the Sample To do List App"

#GET Retrive all itens
@app.route("/items", methods=['GET']) # pagina principal
def get_itens():
    return jsonify(items)

#GET Retrive a specific item by the id
@app.route("/items/<int:item_id>", methods=['GET'])
def get_item(item_id):
    item = next((item for item in items if item['id']==item_id),None)
    if item == None:
        return jsonify({'error':'item not found'})
    return jsonify(item)

#post create a new task
@app.route("/items", methods=['POST'])
def create_item():
    if not request.json or not 'name' in request.json:
        return jsonify({'error':'item not found'})
    
    #adiciona um novo item a partir do ultimo id
    new_item ={'id': items[-1]['id']+1 if items else 1,
               'name':request.json['name'],
               'description': request.json['description']}
    
    items.append(new_item)
    return jsonify(new_item)


#PUT: UPDAtE a specific item
@app.route("/items/<int:item_id>", methods=['PUT']) # pagina principal
def update_item(item_id):
    item = next((item for item in items if item['id']==item_id),None)
    if item == None:
        return jsonify({'error':'item not found'})
    
    item['name'] = request.json.get('name', item['name'])
    item['description'] = request.json.get('description', item['description'])
    return jsonify(item)

#DELETE AN ITEM
@app.route("/items/<int:item_id>", methods=['DELETE']) # pagina principal
def delete_item(item_id):
    #recupera cada item e retorna caso não seja igual ao item_id
    global items
    items = [item for item in items if item['id']!=item_id]
    return jsonify({'result':'item deleted'})

if __name__ == "__main__":
    app.run(debug = True)