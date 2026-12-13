# Mary Satellite: linux-voice-assistant 2.1.1 as a Home Assistant app.
# Mirrors the upstream Dockerfile (python:3.13-slim-trixie, libmpv2), single stage.
FROM python:3.13-slim-trixie

ENV LANG=C.UTF-8 \
    DEBIAN_FRONTEND=noninteractive \
    PYTHONUNBUFFERED=1 \
    XDG_CACHE_HOME=/tmp/.cache

RUN apt-get update && \
    apt-get install --yes --no-install-recommends \
        build-essential \
        avahi-utils \
        pulseaudio-utils \
        alsa-utils \
        pipewire-bin \
        pipewire-alsa \
        pipewire-pulse \
        libmpv2 \
        libasound2-plugins \
        ca-certificates \
        iproute2 \
        procps \
    && apt-get clean && rm -rf /var/lib/apt/lists/*

WORKDIR /app
ADD https://github.com/OHF-Voice/linux-voice-assistant/archive/refs/tags/v2.1.1.tar.gz /tmp/lva.tar.gz
RUN tar -xzf /tmp/lva.tar.gz -C /app --strip-components=1 && rm /tmp/lva.tar.gz && \
    python -m venv .venv && \
    .venv/bin/pip install --no-cache-dir . && \
    find .venv -name '__pycache__' -prune -exec rm -rf {} +

COPY run.py /run.py
CMD ["python3", "/run.py"]

COPY wakewords/ /app/wakewords/custom/microwakeword/
