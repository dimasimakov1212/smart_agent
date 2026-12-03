# syntax=docker/dockerfile:1
FROM python:3.12-slim AS builder

ENV DEBIAN_FRONTEND=noninteractive
ENV PIP_ROOT_USER_ACTION=ignore

WORKDIR /app

# Устанавливаем системные зависимости, необходимые для сборки (например, для psycopg)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Копируем только файл зависимостей для кэширования этого слоя Docker
COPY pyproject.toml .
COPY app/ ./app/

# Устанавливаем зависимости и сам проект (без dev-зависимостей)
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir .

# === Финальный легкий образ ===
FROM python:3.12-slim AS runtime

WORKDIR /app

# Создаем непривилегированного пользователя для безопасности (best practice)
RUN useradd --create-home --shell /bin/bash appuser && \
    chown -R appuser:appuser /app

USER appuser

# Копируем установленные пакеты и код из стадии builder
COPY --from=builder /usr/local/lib/python3.12/site-packages /usr/local/lib/python3.12/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin
COPY --chown=appuser:appuser app/ ./app/
COPY --chown=appuser:appuser pyproject.toml .

# Открываем порт, который слушает Uvicorn
EXPOSE 8000

# Команда запуска приложения
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
