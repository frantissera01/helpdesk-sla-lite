FROM python:3.12-slim

WORKDIR /code

# Dependencias del sistema mínimas
RUN apt-get update && apt-get install -y --no-install-recommends build-essential \
  && rm -rf /var/lib/apt/lists/*

# Instalar deps primero (mejor cache)
COPY requirements.txt /code/requirements.txt
RUN pip install --no-cache-dir -U pip && \
    pip install --no-cache-dir -r requirements.txt

# Copiar código
COPY app /code/app
COPY alembic /code/alembic
COPY alembic.ini /code/alembic.ini

ENV PYTHONUNBUFFERED=1
ENV PYTHONPATH=/code

EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
