# CipherQC Python backend
FROM python:3.12-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    git \
    && rm -rf /var/lib/apt/lists/*

# Install uv for fast package management
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

# Copy dependency files
COPY pyproject.toml ./

# Install dependencies
RUN uv sync --frozen --no-dev

# Copy application
COPY cipherqc/ ./cipherqc/
COPY rules/ ./rules/

# Create non-root user
RUN useradd -m -u 1000 cipherqc
USER cipherqc

EXPOSE 8000

CMD ["uv", "run", "uvicorn", "cipherqc.api.main:app", "--host", "0.0.0.0", "--port", "8000"]
