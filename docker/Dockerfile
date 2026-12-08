FROM python:3.12-slim

WORKDIR /app

RUN pip install --no-cache-dir uv

COPY pyproject.toml uv.lock .python-version ./
COPY src ./src
COPY config ./config

RUN uv sync --frozen --no-dev

ENTRYPOINT ["uv", "run", "sm"]
CMD ["--help"]
