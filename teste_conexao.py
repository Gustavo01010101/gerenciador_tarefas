from repositorio.conexao import criar_conexao

try:
    conn = criar_conexao()
    print("✅ Conexão com o MySQL bem-sucedida!")
    conn.close()
except Exception as e:
    print("❌ Erro ao conectar:", e)
