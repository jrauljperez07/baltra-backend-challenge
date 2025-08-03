FROM python:3.11-bullseye

LABEL maintainer="Baltra Backend Challenge < Jesus Raul Jimenez Perez"

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

COPY ./requirements.txt /tmp/requirements.txt
COPY ./requirements.dev.txt /tmp/requirements.dev.txt

COPY ./app /app
COPY ./scripts /scripts
WORKDIR /app

EXPOSE 8000

ARG DEV=false

RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        gcc \
        build-essential \
        libpq-dev \
        libffi-dev \
        libjpeg-dev \
        zlib1g-dev \
        curl && \
    pip install --upgrade pip && \
    pip install -r /tmp/requirements.txt && \
    if [ "$DEV" = "true" ]; then \
        pip install -r /tmp/requirements.dev.txt ; \
    fi && \
    apt-get purge -y --auto-remove gcc build-essential && \
    rm -rf /var/lib/apt/lists/* /tmp/*

ENV PATH="/scripts:$PATH"
ENV PYTHONPATH="/app"

RUN adduser --disabled-password --gecos "" baltra-user && \
    chown -R baltra-user /app /scripts && \
    chmod -R +x /scripts

USER baltra-user