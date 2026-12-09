FROM python:3.12-slim AS runtime
COPY --from=ghcr.io/astral-sh/uv:0.13.10 /uv /bin/uv

WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev

COPY app.py ./
USER 10001:10001
ENTRYPOINT ["/app/.venv/bin/python", "app.py"]
