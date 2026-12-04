
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
import os
import time
import random
import pandas as pd
import hashlib as hash
import streamlit as st
import sqlalchemy as chemy
import email_validator as ev
import mysql.connector as sql
from datetime import datetime, timedelta, timezone
from dotenv import load_dotenv
from core import database as dt
from core.security import hash_password,verify_password,gerar_token_verify


#APENAS COISAS DEFINIDAS NO COMEÇO (VARIAVEIS/VALORES)
#------------------------------------------------------------------------------
url_conexao = f"mysql+mysqlconnector://{dt.db_user}:{dt.senha_forte}@{dt.db_host}:{3306}/{dt.db_name}"

# aguarda o container do mysql aceitar conexões e garante que o banco exista, pq direto dava bug
for tentativa in range(15):
    try:
        dt.criar_tabela()
        break
    except Exception:
        time.sleep(2)
engine = chemy.create_engine(url_conexao)


css_path = Path(__file__).resolve().parents[1] / "assets" / "style.css"
with open(css_path, "r", encoding="utf-8") as style:
    css = style.read()


#FUNÇÕES PARA SER CHAMADA POSTERIOMENTES
#------------------------------------------------------------------------------
#------------------------------------------------------------------------------
#sistema de navegação de paginas
#------------------------------------------------------------------------------
if "logado"not in st.session_state:
    st.session_state["logado"] = False
if (st.session_state["logado"]==True):
    pg=st.navigation([
        st.Page("pages/dashboard.py", title="Dashboard", url_path="dashboard")],
        position="hidden")#esconde a barra lateral de navegação
    pg.run()    
else:
    #FRONTENT DA PAGINA
    #------------------------------------------------------------------------------
    #pego um parametro do streamlit o titulo 
    def texto_neon(texto):
        html = ""
        for letra in texto:
            if letra == " ":
                html += " "
            else:
                # o atraso negativo faz cada letra já começar em uma cor diferente e seguir o ciclo
                atraso = round(random.uniform(-4.0, 0.0), 2)
                html += f'<span class="letra-neon" style="animation-delay: {atraso}s;">{letra}</span>'
        return f"<h1>{html}</h1>"
    st.markdown(texto_neon("CONTROLE FINANCEIRO"), unsafe_allow_html=True)
    st.markdown(f"<style>{css}</style>",unsafe_allow_html=True)
    #faz uma linha que separa
    st.divider()
    #subtitulo
    st.subheader("LOGIN")

    #sistema de email ainda sem filto e segurança
    email = st.text_input("Usuario/Email")
    senha = st.text_input("Senha", type="password")#type="password" esconde o texto
    token_url = st.query_params.get("verify")

    if token_url:
        with engine.begin() as conn:
            user = conn.execute(
                chemy.text("""
                    SELECT id, verification_expires_at
                    FROM users
                    WHERE verification_token = :token
                    AND is_verified = FALSE
                    LIMIT 1
                """),
                {"token": token_url}
            ).mappings().first()

            if not user:
                st.error("Token inválido ou já usado.")
            elif user["verification_expires_at"] < datetime.now(timezone.utc).replace(tzinfo=None):
                st.error("Token expirado. Crie a conta novamente.")
            else:
                conn.execute(
                    chemy.text("""
                        UPDATE users
                        SET is_verified = TRUE,
                            verification_token = NULL,
                            verification_expires_at = NULL
                        WHERE id = :id
                    """),
                    {"id": user["id"]}
                )
                st.success("Email confirmado! Agora você pode fazer login.")
                st.query_params.clear()
        
        
    #------------------------------------------------------------------------------
    #SISTEMA DE LOGIN
    #------------------------------------------------------------------------------
    #BOTÃO DE ENTRAR
    if st.button("Entrar"):
        with engine.connect() as conn:
            query = chemy.text("""
                SELECT id, email, password_hash, is_verified
                FROM users
                WHERE email = :email
                LIMIT 1
            """)
            user = conn.execute(query, {"email": email}).mappings().first()

        if not user:
            st.error("Email ou senha incorretos")
        elif not verify_password(senha, user["password_hash"]):
            st.error("Email ou senha incorretos")
        elif not user["is_verified"]:
            st.warning("Confirme seu email antes de entrar.")
        else:
            st.session_state["logado"] = True
            st.session_state["user_id"] = user["id"]
            st.rerun()
    #---------------------------------------------------------------------------------
    #EMAIL E SENHA
    @st.dialog("Criar conta")
    def criar_pop_up():
        criar_email = st.text_input("EMAIL")
        criar_senha = st.text_input("SENHA")

        if st.button("Confirma"):
            try:
                email_info = ev.validate_email(criar_email, check_deliverability=False)
                criar_email = email_info.normalized

                senha_hash = hash_password(criar_senha)
                token, expira_em = gerar_token_verify()

                with engine.begin() as conn:
                    # verifica se ja existe
                    existe = conn.execute(
                        chemy.text("SELECT id FROM users WHERE email = :email"),
                        {"email": criar_email}
                    ).mappings().first()

                    if existe:
                        st.error("Esse email já esta cadastrado.")
                        return

                    conn.execute(
                        chemy.text("""
                            INSERT INTO users (email, password_hash, is_verified, verification_token, verification_expires_at)
                            VALUES (:email, :password_hash, FALSE, :token, :expira_em)
                        """),
                        {
                            "email": criar_email,
                            "password_hash": senha_hash,
                            "token": token,
                            "expira_em": expira_em,
                        }
                    )

                st.success("Conta criada! Depois confirme seu email.")
                st.info(f"Token de teste (depois vai por email): {token}")
            except ev.EmailNotValidError:
                st.error("Email invalido.")
    if st.button("Criar conta"):
        criar_pop_up()
            
    #------------------------------------------------------------------------------
    #def chamar_sql(test1,test2):
    #            query =f"""SELECT :email FROM :user WHERE is_active"""
    #            dados = pd.read_sql(chemy.text(query), con=engine , params= test1,test2)
     #       emails = chamar_sql("email","user")
     #       senhas = chamar_sql("password","user")
     #       chamar_sql()