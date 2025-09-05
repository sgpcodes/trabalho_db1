from pymongo import MongoClient
from dotenv import load_dotenv
import os

# Carregar variáveis de ambiente
load_dotenv()

# Conectar ao MongoDB
client = MongoClient(os.getenv("MONGO_URI"))
db = client[os.getenv("MONGO_DB")]
collection = db["usuarios"]

# CREATE
def create_usuario(nome, idade, email):
    usuario = {"nome": nome, "idade": idade, "email": email}
    result = collection.insert_one(usuario)
    print(f"Usuário criado com ID: {result.inserted_id}")

# READ
def read_usuarios():
    for usuario in collection.find():
        print(usuario)

# UPDATE
def update_usuario(nome, novo_email):
    result = collection.update_one(
        {"nome": nome},
        {"$set": {"email": novo_email}}
    )
    if result.modified_count > 0:
        print("Usuário atualizado com sucesso!")
    else:
        print("Usuário não encontrado.")

# DELETE
def delete_usuario(nome):
    result = collection.delete_one({"nome": nome})
    if result.deleted_count > 0:
        print("Usuário deletado com sucesso!")
    else:
        print("Usuário não encontrado.")

# Teste
if __name__ == "__main__":
    # Criando usuários
    create_usuario("Sara", 25, "sara@email.com")
    create_usuario("João", 30, "joao@email.com")

    # Lendo todos
    print("\n--- Usuários cadastrados ---")
    read_usuarios()

    # Atualizando um usuário
    print("\n--- Atualizando usuário ---")
    update_usuario("Sara", "novo_email@email.com")
    read_usuarios()

    # Deletando um usuário
    print("\n--- Deletando usuário ---")
    delete_usuario("João")
    read_usuarios()
