import secrets as sc
from datetime import datetime, timedelta, timezone
#datetime-data e hora|timedelta-representa uma duração|timezone-perimite trabalhar com fuso

#passlib para gerar hash|cryptcontext objeto que gerencia o algoritmo hash
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")#deprecated so para caso eu trocar o algoritmo

def hash_password(password:str) -> str:
    #recebe a senha em texto e devolve o hash
    return pwd_context.hash(password)

def verify_password(password:str,password_hash:str) -> bool:
    #se a senha digitada é igual ao hash no banco
    return pwd_context.verify(password,password_hash)
def gerar_token_verify() -> tuple[str,datetime]:
    #token e data e hora para acabar
    token=sc.token_urlsafe(32)
    expira_em=datetime.now(timezone.utc)+timedelta(hours=24)
    return token,expira_em

