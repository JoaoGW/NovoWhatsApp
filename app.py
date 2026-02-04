from flask import Flask, render_template, request, jsonify
from flask_socketio import SocketIO
from flask_login import LoginManager, login_user, logout_user, current_user, login_required
from database import db
from models.user import User
from models.contacts import Contacts
import bcrypt

app = Flask(__name__)
app.config["SECRET_KEY"] = "secret_key"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"

socketio = SocketIO(app)
login_manager = LoginManager()

db.init_app(app)
login_manager.init_app(app)
import models

# ARMAZENAMENTO DE INFORMAÇÕES DE MENSAGENS
historico_mensagens = []

# LOGIN
@login_manager.user_loader
def load_user(user_id):
  return User.get(user_id)

@app.route("/login", methods=["POST"])
def login():
  data = request.json
  username = data.get("username")
  password = data.get("password")

  if username and password:
    user = User.query.filter_by(username = username).first()

    if user and bcrypt.checkpw(str.encode(password), user.password.encode("utf-8")):
      login_user(user)
      print(current_user.is_authenticated)
      return jsonify({"message": "Autenticação realizada com sucesso!"})

    return jsonify({"message": "Credenciais inválidas"}), 400
  
@app.route("/signup", methods=["POST"])
def create_user():
  data = request.json
  username = data.get("username")
  password = data.get("password")

  if username and password:
    hashed_password = bcrypt.hashpw(str.encode(password), bcrypt.gensalt()).decode("utf-8")
    user = User(username=username, password=hashed_password)
    db.session.add(user)
    db.session.commit()
    return jsonify({"message": "Usuario cadastrado com sucesso"})

  return jsonify({"message": "Dados invalidos"}), 400
  
@app.route("/logout", methods=["GET"])
@login_required
def logout():
  logout_user()
  return jsonify({"message": "Logout realizado com sucesso!"})

# ROTAS
# ROTAS DE AUTENTICAÇÃO
@app.route("/", methods=["GET"])
def initial():
  return render_template("signin.html")

@app.route("/signin", methods=["GET"])
def signin():
  return render_template("signin.html")

@app.route("/signup", methods=["GET"])
def signup():
  return render_template("signup.html")

@app.route("/conversas", methods=["GET"])
@login_required
def index_page():
  return render_template("index.html")

@app.route("/users/<int:id>", methods=["GET"])
@login_required
def take_profile(id):
  user = None
  users = User.query.all()

  for profiles in users:
    if profiles.id == id:
      user = profiles
      break
  print("Usuário encontrado:", user.username)

  if user == None:
    return jsonify({ "message": "Não foi possível encontrar um usuário com este identificador" }), 404
  
  return jsonify({ "message": "Usuário encontrado com o identificador especificado" })

@app.route("/users/<int:id>", methods=["PUT"])
@login_required
def update_profile(id):
  user = None
  users = User.query.all()

  for profiles in users:
    if profiles.id == id:
      user = profiles
      break

  if user == None:
    return jsonify({ "message": "Não foi possível encontrar o usuário especificado com este identificador!" }), 404
  
  data = request.get_json()
  if not data["password"]:
    return jsonify({ "message": "As informações do novo password são inválidas" })
  
  hashed_password = bcrypt.hashpw(str.encode(data["password"]), bcrypt.gensalt()).decode("utf-8")
  user.password = hashed_password
  db.session.commit()

  return jsonify({ "message": "A senha do usuário foi atualizada com sucesso" })

@app.route("/users/<int:id>", methods=["DELETE"])
@login_required
def delete_profile(id):
  user = None
  users = User.query.all()

  for profiles in users:
    if profiles.id == id:
      user = profiles
      break

  if user == None:
    return jsonify({ "message": "O usuário especificado com este identificador não foi encontrado." }), 401

  db.session.delete(user)
  db.session.commit()

  return jsonify({ "message": "O usuário especificado foi deletado com sucesso." })

# ROTAS DE CONTATOS
@app.route("/contacts", methods=["POST"])
@login_required
def create_new_contact():
  todos_contatos = User.query.all()
  contato_pai = None

  for parente in todos_contatos:
    if parente.id == current_user.id:
      contato_pai = parente
      break

  if contato_pai == None:
    return jsonify({ "message": "O usuário pai dos contatos não existe com este identificador" }), 401

  data = request.get_json()
  nome_contato = data.get("nome")
  telefone_contato = data.get("telefone")

  if not nome_contato or not telefone_contato:
    return({ "messsage": "Os valores para o Nome do Contato ou para o Telefone do Contato são inválidos!" }), 401
  
  new_contact = Contacts(user_id = current_user.id, name = nome_contato, number = telefone_contato)
  db.session.add(new_contact)
  db.session.commit()

  return jsonify({ "message": "Novo contato criado com sucesso" })

@app.route("/contacts", methods=["GET"])
@login_required
def all_contacts_from_user():
  user_id = current_user.id
  contacts = Contacts.query.filter_by(user_id = user_id).all()

  if contacts:
    print("Aqui estão todos os contatos deste usuário especificado:", contacts)
    return jsonify({ "message": "Contatos do usuário encontrados com sucesso" })
  
  return jsonify({ "messages": "Não há contatos para este usuário atual" }), 401

@app.route("/contacts/<int:id>", methods=["GET"])
@login_required
def specific_contact_from_user(id):
  user_id = current_user.id
  desired_contact = Contacts.query.filter_by(user_id = user_id, id = id).first()

  if desired_contact:
    print("Aqui estão as informações do contato especificado => Nome: %s, Telefone: %s" %(desired_contact.name, desired_contact.number))
    return jsonify({ "message": "Informações do contato encontrados com sucesso" })
  
  return jsonify({ "messages": "Não há informações para este contato atual" }), 401

@app.route("/contacts/<int:id>", methods=["PUT"])
@login_required
def update_contact(id):
  user_id = current_user.id
  desired_contact = Contacts.query.filter_by(user_id = user_id, id = id).first()

  if not desired_contact:
    return jsonify({ "message": "Não há contatos para este usuário com este identificador" }), 401
  
  data = request.get_json()

  if not data:
    return jsonify({ "message": "Não foram encontradas informações no corpo da requisição" }), 401

  desired_contact.name = data["name"]
  desired_contact.number = data["number"]
  db.session.commit()

  return jsonify({ "message": "Os dados do contato selecionado foram atualizados com sucesso" })

@app.route("/contacts/<int:id>", methods=["DELETE"])
@login_required
def delete_contact(id):
  user_id = current_user.id
  desired_contact = Contacts.query.filter_by(user_id = user_id, id = id).first()

  if not desired_contact:
    return jsonify({ "message": "Não há um contato com este identificador especificado" }), 401
  
  db.session.delete(desired_contact)
  db.session.commit()

  return jsonify({ "message": "Contato excluído com sucesso" })

# WEBSOCKETS
@socketio.on("connect")
def handle_connect():
  print("Cliente conectado ao servidor")

@socketio.on("message")
def handle_message_sent(message_text):
  if (len(message_text) > 0) == False:
    print("A mensagem enviada está vazia")
    return
  
  historico_mensagens.append(message_text)
  socketio.emit("message", message_text, skip_sid=request.sid)
  print("Mensagem enviada por usuário com sucesso")

@socketio.on("disconnect")
@login_required
def handle_disconnect():
  logout_user()

if __name__ == "__main__":
  socketio.run(app, debug=True)