FROM python:3.10-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

# Установка IPFS (опционально)
RUN apt-get update && apt-get install -y curl && \
    curl -O https://dist.ipfs.tech/kubo/0.21.1/kubo_0.21.1_linux-amd64.tar.gz && \
    tar -xvzf kubo_0.21.1_linux-amd64.tar.gz && \
    cd kubo && ./install.sh

COPY . .

CMD ["python", "server/app.py"]