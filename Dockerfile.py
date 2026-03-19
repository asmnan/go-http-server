FROM debian:stable-slim

RUN apt update && apt install -y python3 && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY main.py /app/main.py
COPY books/ /app/books/

CMD ["python3", "main.py"]
