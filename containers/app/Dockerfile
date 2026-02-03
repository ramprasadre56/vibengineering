ARG OPENHANDS_BUILD_VERSION=dev
FROM node:25.5-trixie-slim AS frontend-builder

WORKDIR /app

COPY frontend/package.json frontend/package-lock.json ./
RUN npm ci

COPY frontend ./
RUN npm run build

FROM python:3.13.7-slim-trixie AS base
FROM base AS backend-builder

WORKDIR /app
ENV PYTHONPATH='/app'

ENV POETRY_NO_INTERACTION=1 \
    POETRY_VIRTUALENVS_IN_PROJECT=1 \
    POETRY_VIRTUALENVS_CREATE=1 \
    POETRY_CACHE_DIR=/tmp/poetry_cache

RUN apt-get update -y \
    && apt-get install -y curl make git build-essential jq gettext \
    && python3 -m pip install poetry --break-system-packages

COPY pyproject.toml poetry.lock ./
RUN touch README.md
RUN export POETRY_CACHE_DIR && poetry install --no-root && rm -rf $POETRY_CACHE_DIR

FROM base AS vibengineering-app

WORKDIR /app

# re-declare for this section
ARG OPENHANDS_BUILD_VERSION

ENV RUN_AS_OPENHANDS=true
# A random number--we need this to be different from the user's UID on the host machine
ENV OPENHANDS_USER_ID=42420
ENV SANDBOX_LOCAL_RUNTIME_URL=http://host.docker.internal
ENV USE_HOST_NETWORK=false
ENV WORKSPACE_BASE=/opt/workspace_base
ENV OPENHANDS_BUILD_VERSION=$OPENHANDS_BUILD_VERSION
ENV SANDBOX_USER_ID=0
ENV FILE_STORE=local
ENV FILE_STORE_PATH=/.vibengineering
ENV INIT_GIT_IN_EMPTY_WORKSPACE=1
RUN mkdir -p $FILE_STORE_PATH
RUN mkdir -p $WORKSPACE_BASE

RUN apt-get update -y \
    && apt-get install -y curl ssh sudo \
    && rm -rf /var/lib/apt/lists/*

# Default is 1000, but OSX is often 501
RUN sed -i 's/^UID_MIN.*/UID_MIN 499/' /etc/login.defs
# Default is 60000, but we've seen up to 200000
RUN sed -i 's/^UID_MAX.*/UID_MAX 1000000/' /etc/login.defs

RUN groupadd --gid $OPENHANDS_USER_ID vibengineering
RUN useradd -l -m -u $OPENHANDS_USER_ID --gid $OPENHANDS_USER_ID -s /bin/bash vibengineering && \
    usermod -aG vibengineering vibengineering && \
    usermod -aG sudo vibengineering && \
    echo '%sudo ALL=(ALL) NOPASSWD:ALL' >> /etc/sudoers
RUN chown -R vibengineering:vibengineering /app && chmod -R 770 /app
RUN sudo chown -R vibengineering:vibengineering $WORKSPACE_BASE && sudo chmod -R 770 $WORKSPACE_BASE
USER vibengineering

ENV VIRTUAL_ENV=/app/.venv \
    PATH="/app/.venv/bin:$PATH" \
    PYTHONPATH='/app'

COPY --chown=vibengineering:vibengineering --chmod=770 --from=backend-builder ${VIRTUAL_ENV} ${VIRTUAL_ENV}

COPY --chown=vibengineering:vibengineering --chmod=770 ./skills ./skills
COPY --chown=vibengineering:vibengineering --chmod=770 ./vibengineering ./vibengineering
COPY --chown=vibengineering:vibengineering --chmod=777 ./vibengineering/runtime/plugins ./vibengineering/runtime/plugins
COPY --chown=vibengineering:vibengineering pyproject.toml poetry.lock README.md MANIFEST.in LICENSE ./

# This is run as "vibengineering" user, and will create __pycache__ with vibengineering:vibengineering ownership
RUN python vibengineering/core/download.py # No-op to download assets
# Add this line to set group ownership of all files/directories not already in "app" group
# vibengineering:vibengineering -> vibengineering:vibengineering
RUN find /app \! -group vibengineering -exec chgrp vibengineering {} +

COPY --chown=vibengineering:vibengineering --chmod=770 --from=frontend-builder /app/build ./frontend/build
COPY --chown=vibengineering:vibengineering --chmod=770 ./containers/app/entrypoint.sh /app/entrypoint.sh

USER root

WORKDIR /app

ENTRYPOINT ["/app/entrypoint.sh"]
CMD ["uvicorn", "vibengineering.server.listen:app", "--host", "0.0.0.0", "--port", "3000"]
