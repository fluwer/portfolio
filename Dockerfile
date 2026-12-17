FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PORT=8080

WORKDIR /app

# Зависимости отдельным слоем: пересобираются только при изменении pyproject/lock
COPY pyproject.toml poetry.lock ./
RUN pip install poetry==1.8.5 \
    && poetry config virtualenvs.create false \
    && poetry install --only main --no-root --no-interaction \
    && pip uninstall -y poetry

COPY . .

EXPOSE 8080
CMD ["python", "main.py"]
