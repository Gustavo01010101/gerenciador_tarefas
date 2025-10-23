import mysql.connector

def criar_conexao():
    return mysql.connector.connect(
        host="localhost",
        user="root",          
        password="gu123", 
        database="gerenciador_tarefas"
    )
