FROM python:3.12-slim AS builder
WORKDIR /build
COPY gateway/requirements.txt requirements.txt
RUN python -m pip install --no-cache-dir --no-compile --prefix=/opt/deps -r requirements.txt

FROM python:3.12-slim
ENV PYTHONPATH="/opt/deps/lib/python3.12/site-packages" PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
RUN rm -rf /usr/local/lib/python3.12/site-packages/pip* /root/.cache/pip \
    && rm -f /usr/local/bin/pip* && useradd --create-home --uid 10001 app
COPY --from=builder /opt/deps /opt/deps
WORKDIR /app
COPY --chown=app:app gateway gateway
USER app
CMD ["python", "-m", "gateway.main"]
