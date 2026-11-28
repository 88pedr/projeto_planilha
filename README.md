Rascunho de readme.md
# Projeto Planilha

Aplicação web de **controle financeiro** desenvolvida com **Python, Streamlit e MySQL**.  
O projeto permite cadastrar usuários, registrar lançamentos financeiros e visualizar um resumo mensal com receitas, despesas e lucro líquido.

## Funcionalidades

- **Login e cadastro de usuário**
  - Tela inicial com autenticação por e-mail e senha.
  - Cadastro de conta por popup.

- **Dashboard financeiro**
  - Resumo do mês selecionado com:
    - Receitas (entradas pagas)
    - Despesas (saídas pagas)
    - Lucro líquido

- **Gestão de lançamentos**
  - Abas separadas para **Fornecedores**, **Clientes** e **Dívidas/Débitos**.
  - Tabelas editáveis na interface (adicionar, editar e remover linhas).
  - Salvamento das alterações no banco de dados.

- **Controle por mês de referência**
  - Filtro de mês na barra lateral.
  - Rolagem de itens não pagos para o mês seguinte.

- **Banco de dados MySQL**
  - Criação automática do banco e das tabelas na inicialização do módulo de banco.

## Tecnologias

- [Python](https://www.python.org/)
- [Streamlit](https://streamlit.io/)
- [MySQL 8](https://www.mysql.com/)
- [SQLAlchemy](https://www.sqlalchemy.org/)
- [mysql-connector-python](https://dev.mysql.com/doc/connector-python/en/)
- [Pandas](https://pandas.pydata.org/)
- [python-dotenv](https://pypi.org/project/python-dotenv/)
- [Docker](https://www.docker.com/) / Docker Compose

## Estrutura do projeto

```text
.
├── .env.exemple              # Exemplo de variáveis de ambiente
├── docker-compose.yml        # Serviços MySQL + Streamlit
├── Dockerfile                # Imagem da aplicação Streamlit
├── requirements.txt          # Dependências Python
├── main.py                   # Tela de login/cadastro e navegação
├── database.py               # Conexão MySQL e criação de banco/tabelas
├── pg/
│   └── ds.py                 # Dashboard e gestão financeira
└── readme.md

```
Como executar com Docker

1. Clonar o repositório
git clone https://github.com/88pedr/projeto_planilha.git
cd projeto_planilha

2. Configurar variáveis de ambiente

Crie um arquivo .env com base no .env.exemple:

SENHAS=sua_senha_mysql
DB_USER=root
HOST=mysql
DATABASE=projeto_planilha
PORTA1=3306:3306
PORTA2=8501:8501

Ajuste as portas conforme sua máquina. No Docker Compose, o serviço Streamlit usa o host mysql para acessar o banco.

3. Subir os containers

docker compose up --build

4. Acessar a aplicação

Abra no navegador:
http://localhost:8501
Como executar localmente (sem Docker)
1. Crie e ative um ambiente virtual.
2. Instale as dependências:
pip install -r requirements.txt
3. Configure o .env apontando para o seu MySQL local.
4. Garanta que o MySQL esteja rodando.
5. Execute a aplicação:
streamlit run main.py
Banco de dados

O projeto cria/verifica as seguintes tabelas:
- fornecedores
- clientes
- debitos
- user
- user_data

Os lançamentos financeiros usam campos como nome, valor/saldo, data, mês de referência e status de pagamento.

Melhorias futuras
- Corrigir/ajustar fluxo de cadastro e autenticação (validação e persistência de credenciais).
- Remover caminhos hardcoded e tornar a configuração mais portável.
- Adicionar hash de senha e boas práticas de segurança.
- Criar testes automatizados.
- Melhorar modelagem do banco e migrações.
- Evoluir relatórios e integrações (ex.: exportação/análises externas).

Status
Projeto em desenvolvimento não está perfeito, contém diversos erros, mas com o tempo vou melhorar e termina ainda todos os projetos que planejei para esse ano usando esse projeto como parte dos meus estudos em Python, banco de dados e desenvolvimento de aplicações.

---
