FROM python:3.12-slim AS builder
WORKDIR /build
COPY storage_service/requirements.txt requirements.txt
RUN python -m pip install --no-cache-dir --no-compile --prefix=/opt/deps -r requirements.txt

FROM python:3.12-slim
ENV PYTHONPATH="/opt/deps/lib/python3.12/site-packages" PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
RUN apt-get update && apt-get install -y --no-install-recommends libpq5 \
    && rm -rf /var/lib/apt/lists/* /usr/local/lib/python3.12/site-packages/pip* /root/.cache/pip \
    && rm -f /usr/local/bin/pip* && useradd --create-home --uid 10001 app
COPY --from=builder /opt/deps /opt/deps
WORKDIR /app
COPY --chown=app:app storage_service storage_service
USER app
CMD ["python", "-m", "storage_service.main"]
