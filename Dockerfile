FROM python:3.12-slim

# Ajustes de Python e caminho do projeto
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONPATH=/app 

WORKDIR /app

# (Opcional) ferramentas básicas; pode remover se quiser mais leve
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
  && rm -rf /var/lib/apt/lists/*

# Dependências Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Código da aplicação
COPY . .

# Comando padrão (pode ser sobrescrito pelo `docker compose run ...`)
CMD ["python", "main.py"]
