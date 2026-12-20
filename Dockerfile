FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    HOST=0.0.0.0 \
    PORT=8765 \
    DATA_DIR=/data

WORKDIR /app

# Create persistent SQLite volume directory
RUN mkdir -p /data

COPY knowledge_base.py payments.py qr_mini.py storage.py server.py ./
COPY static ./static

EXPOSE 8765

HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 \
  CMD python3 -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:' + __import__('os').environ.get('PORT', '8765') + '/api/health', timeout=3)" || exit 1

CMD ["python3", "server.py"]
