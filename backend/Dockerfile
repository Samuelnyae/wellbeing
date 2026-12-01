FROM python:3.12-slim@sha256:191083cdf6c7bda8c76158983163ead5d5cf7b77cf3033e805bb0f5296f51b4b

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /srv

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY app ./app

# Render mounts Docker secret files for group 1000. Add the app user to that group;
# Compose may override the runtime user with APP_UID and APP_GID for local secret files.
RUN if ! getent group 1000 >/dev/null; then groupadd --gid 1000 render-secrets; fi \
    && useradd --uid 10001 --user-group --no-create-home --shell /usr/sbin/nologin app \
    && usermod --append --groups 1000 app
USER 10001

EXPOSE 8000
CMD ["sh", "-c", "uvicorn --factory app.entrypoint:create_production_app --host 0.0.0.0 --port ${PORT:-8000}"]
