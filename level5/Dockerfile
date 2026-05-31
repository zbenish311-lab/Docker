FROM python:3.11-slim AS builder
WORKDIR /build
COPY requirements.txt .
RUN pip install --user --no-cache-dir -r requirements.txt

FROM python:3.11-slim

LABEL maintainer="zbenish311@gmail.com"
LABEL version="1.0.0"
LABEL description="Production-grade Flask API with SQLite persistence."

ARG APP_VERSION=1.0.0
ARG APP_ENV=production
ENV APP_VERSION=${APP_VERSION}
ENV APP_ENV=${APP_ENV}
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PATH=/root/.local/bin:$PATH

RUN apt-get update && \
    apt-get install -y --no-install-recommends curl && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY --from=builder /root/.local /root/.local
COPY app.py .

RUN mkdir -p /app/data

EXPOSE 5000
VOLUME ["/app/data"]

HEALTHCHECK --interval=30s --timeout=10s --start-period=15s --retries=3 \
  CMD curl -f http://localhost:5000/healthz || exit 1

CMD ["python", "app.py"]