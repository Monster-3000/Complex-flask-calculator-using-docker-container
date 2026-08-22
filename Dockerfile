FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt requirements.txt

# Install curl (used by HEALTHCHECK) and Python deps in one layer
RUN apt-get update \
    && apt-get install -y --no-install-recommends curl \
    && rm -rf /var/lib/apt/lists/* \
    && pip install --no-cache-dir -r requirements.txt

COPY . .

# Add a non-root user for security
RUN useradd -m calcuser
USER calcuser

EXPOSE 5000

HEALTHCHECK --interval=30s --timeout=3s CMD curl --fail http://localhost:5000/health || exit 1

# Run the app directly (main.py starts the Flask app)
CMD ["python", "main.py"]
