FROM python:3.12-slim-trixie
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app
COPY pyproject.toml .
RUN uv sync
COPY . .
 

ENV FLASK_APP=src/main.py
CMD ["uv", "run", "flask", "run", "--host=0.0.0.0"]