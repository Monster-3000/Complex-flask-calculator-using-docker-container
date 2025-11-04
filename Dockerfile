FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Healthcheck (ensure you have /health route in Flask app)
HEALTHCHECK CMD curl --fail http://localhost:5000/health || exit 1

# Add a non-root user for security
RUN useradd -m calcuser
USER calcuser

EXPOSE 5000
CMD ["python", "-m", "flask", "run", "--host=0.0.0.0"]


