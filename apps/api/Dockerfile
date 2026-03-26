# Build context: repo root (to access packages/)
FROM python:3.12-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    gcc \
    g++ \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY apps/api/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copy monorepo packages (maintain existing structure)
COPY packages/adapter /app/packages/adapter
COPY packages/orchestrator /app/packages/orchestrator
COPY packages/memory /app/packages/memory
COPY packages/evolution /app/packages/evolution

# Copy API source
COPY apps/api /app/apps/api

# Install local packages
RUN pip install -e /app/packages/adapter && \
    pip install -e /app/packages/orchestrator && \
    pip install -e /app/packages/memory && \
    pip install -e /app/packages/evolution

# Create non-root user
RUN useradd -m -u 1000 agora && chown -R agora:agora /app
USER agora

# Expose port
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=40s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1

# Keep /app on sys.path so package-relative imports work
WORKDIR /app

# Run the application
CMD ["uvicorn", "apps.api.main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "4"]
