import os  # Acesso às variáveis de ambiente do sistema
import mysql.connector as sql
from dotenv import load_dotenv  # Carrega variáveis de ambiente de um arquivo .env (se existir)
from pathlib import Path

# carrega .env do diretório atual melhor do que hardcoded que nem antes
env_path = Path(__file__).resolve().parents[1] / ".env"#operador / em Path junta caminhos.

load_dotenv(dotenv_path=env_path, override=True)#se a variavel ja existir no ambiente, sobrescreve com o valor do .env.)

# Se existir /.dockerenv, está dentro do container; caso contrário, está rodando localmente no PC
if os.path.exists("/.dockerenv"):
    db_host = os.getenv("HOST", "mysql")
else:
    db_host = "localhost"

db_name = os.getenv("DATABASE", "projeto_planilha")
db_user = os.getenv("DB_USER", os.getenv("USER", "root"))
senha_forte = os.getenv("SENHAS") or os.getenv("senhas")


# ----------------------------------------------------------------------------
def conectar_servidor():
    """Conecta ao servidor MySQL sem selecionar um banco específico."""
    return sql.connect(
        host=db_host,
        user=db_user,
        password=senha_forte
    )
def conectar_banco1():
    return sql.connect(
        host=db_host,       # endereço do servidor (ex: localhost ou IP)
        user=db_user,     # nome de usuário do MySQL
        password=senha_forte, #uso de .env
        database=db_name   # nome do banco de dados
    )
#----------------------------------------------------------------------------

def criar_database():
    conexao = None
    cursor = None
    try:
        conexao = conectar_servidor()
        cursor = conexao.cursor()
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name}")
        conexao.commit()
    finally:
        if cursor:
            cursor.close()
        if conexao and conexao.is_connected():
            conexao.close()
#CRIAR TABELAS
#----------------------------------------------------------------------------
def criar_tabela():
    conexao=None
    cursor=None
    
    try:
        criar_database()
        conexao = conectar_banco1()
        cursor = conexao.cursor()
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS fornecedores (
        id INT AUTO_INCREMENT PRIMARY KEY,
        nome VARCHAR(30) NOT NULL,
        saldo FLOAT NOT NULL,
        data DATE NOT NULL,
        mes_referencia VARCHAR(10),
        pago BOOLEAN
            )
        """)
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS clientes (
        id INT AUTO_INCREMENT PRIMARY KEY,
        nome VARCHAR(30) NOT NULL,
        saldo FLOAT,
        data DATE NOT NULL,
        mes_referencia VARCHAR(10),
        pago BOOLEAN
        )
        """)
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS debitos(
        id INT AUTO_INCREMENT PRIMARY KEY,
        nome VARCHAR(30) NOT NULL,
        saldo FLOAT NOT NULL,
        data DATE NOT NULL,
        mes_referencia VARCHAR(10),
        pago BOOLEAN
        )
        """)
        cursor.execute("DROP TABLE IF EXISTS `user`")
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
        id INT AUTO_INCREMENT PRIMARY KEY,
        email VARCHAR(255) NOT NULL UNIQUE,
        password_hash VARCHAR(255) NOT NULL,
        is_verified BOOLEAN NOT NULL DEFAULT FALSE,
        verification_token VARCHAR(255),
        verification_expires_at DATETIME,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS user_data(
        id INT AUTO_INCREMENT PRIMARY KEY,
        nome VARCHAR(30),
        phone VARCHAR(20),
        foto_url VARCHAR(255)
        )""")
        conexao.commit()
        print("Tabela verificada/criada com sucesso. Fim do código!")
    except sql.Error as error:
        print(f"Deu erro man na {error}")
        raise #bem legal, ela basicamente captura o erro na tentativa de um try/except e lança para quem chamou a função
    except Exception as erro_geral:
        print(f"Deu erro geral na {erro_geral}")
        raise
    finally:
        if cursor:
            cursor.close()
        if conexao and conexao.is_connected():
            conexao.close()
    #cursor = conexao.cursor()
#----------------------------------------------------------------------------
if __name__ == "__main__":
    criar_tabela()