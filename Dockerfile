FROM python:3.9-slim

# Install dependencies for redis & minio
RUN apt-get update && apt-get install -y redis-server wget && rm -rf /var/lib/apt/lists/*

# Install MinIO server
RUN wget https://dl.min.io/server/minio/release/linux-amd64/minio && \
    chmod +x minio && mv minio /usr/local/bin/

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

# Expose ports
EXPOSE 5000 6379 9000

# Start Redis, MinIO, and Flask in one container
CMD redis-server --daemonize yes && \
    minio server /data --console-address ":9001" & \
    python app.py
