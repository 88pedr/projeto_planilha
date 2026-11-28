import os
import time
import random
import pandas as pd
import hashlib as hash
import streamlit as st
from pathlib import Path
import sqlalchemy as chemy
import email_validator as ev
import mysql.connector as sql
from dotenv import load_dotenv
from core import database as dt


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
    #------------------------------------------------------------------------------
    #SISTEMA DE LOGIN
    #------------------------------------------------------------------------------
    #BOTÃO DE ENTRAR
    if st.button("Entrar"):
        
        def lista_email_senha(emailorsenha):
            query_email=f"SELECT {emailorsenha} FROM user"
            emails=pd.read_sql(chemy.text(query_email),con=engine)
            list_email=emails[f"{emailorsenha}"].dropna().tolist()
            
            return list_email
        if (email in lista_email_senha("email")) and (hash.sha256(senha) in lista_email_senha("pawssword")):
            st.success("Usuario conseguio passar para proxima pagina")
            st.session_state["logado"]=True
            st.rerun()
        else:
            st.write("Senha ou Usuario incorretos")
    @st.dialog("Criar conta")#@ é um decorador que envolve a função abaixo e modifica ela
    def criar_pop_up():
        criar_email = st.text_input("EMAIL")
        criar_senha = st.text_input("SENHA")

        if st.button("Confirma"):
            try:
                with engine.begin() as conn:
                    email_info = ev.validate_email(criar_email,check_deliverability=False)
                    criar_email=email_info.normalized
                    #a crase é pq user é uma palavra reservada
                    query_email =f"""
                    INSERT INTO `user` (email)
                    VALUES (:values)
                    """
                    query_senha=f"""INSERT INTO `user` (pawssword)
                    VALUES (:pass)"""
                    conn.execute(chemy.text(query_email),{
                        #o dois : usa como marcado n se deve usar o : como parte
                        "values":criar_email
                        })
                    conn.execute(chemy.text(query_senha),{
                        "pass":hash.sha256(criar_senha)
                    })
                    st.success("DEU BOM")
                st.rerun()
            except ev.EmailNotValidError as e:
                st.write("DEU ERRO CHEFE")
    if st.button("Cria conta"):
        criar_pop_up()

    #------------------------------------------------------------------------------
    #def chamar_sql(test1,test2):
    #            query =f"""SELECT :email FROM :user WHERE is_active"""
    #            dados = pd.read_sql(chemy.text(query), con=engine , params= test1,test2)
     #       emails = chamar_sql("email","user")
     #       senhas = chamar_sql("password","user")
     #       chamar_sql()