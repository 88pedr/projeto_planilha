FROM python:3
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
#documentação oficial sinaliza que a porta do streamlit é 8501
EXPOSE 8501 
#sem o serve.port e serve.adress nao abre no navegador...
CMD ["python", "-m", "streamlit", "run", "app/main.py", "--server.port=8501", "--server.address=0.0.0.0"]