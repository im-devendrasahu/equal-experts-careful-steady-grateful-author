ARG PYTHON_VERSION=3.11-slim

FROM python:${PYTHON_VERSION} AS builder

WORKDIR /app

COPY requirements.txt .

RUN pip install --upgrade pip && \
    pip install --prefix=/install -r requirements.txt


FROM python:${PYTHON_VERSION}

LABEL org.openconatiners.image.title="equalexperts-careful-steady-grateful-author" \
      org.opencontainers.image.description="A simple Flask application demonstrating API" \
      org.opencontainers.image.version="1.0" \
      org.opencontainers.image.authors="Devendra Sahu 75devendrasahu@gmail.com"

WORKDIR /app

# Copy installed packages from builder
COPY --from=builder /install /usr/local

# Copy application source code
COPY app/main.py app.py

RUN chown -R 1000:1000 /app

USER 1000:1000

CMD ["python", "app.py"]

EXPOSE 5000

HEALTHCHECK --interval=30s --timeout=3s \
  CMD curl -f http://localhost:5000/ || exit 1