FROM python:3.11-slim

WORKDIR /app

# Install git (needed for pip install -e . to get project metadata)
RUN apt-get update && apt-get install -y --no-install-recommends \
    git \
    && rm -rf /var/lib/apt/lists/*

# Copy dependency files first (for better layer caching)
COPY requirements.txt .
COPY requirements-dev.txt .

# Install pinned dependencies
RUN pip install --no-cache-dir -r requirements.txt
RUN pip install --no-cache-dir -r requirements-dev.txt

# Copy the rest of the code
COPY . .

# Install the package in development mode
RUN pip install -e .

# Default command to run tests
CMD ["pytest", "tests/", "-v"]
