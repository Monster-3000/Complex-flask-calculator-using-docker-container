# Complex Flask Calculator (Dockerized)

A simple Flask-based calculator web app packaged to run inside Docker.

## What I changed
- Created an `app/` Python package with the Flask application code and templates.
- Fixed `requirements.txt` so `pip install -r requirements.txt` works.
- Updated the `Dockerfile` to install `curl` (used by the healthcheck) and to run the app with `python main.py`.
- Added a more detailed README with instructions for running locally and with Docker.

## Quick start (local)

1. Create a virtual environment and install dependencies:

   python -m venv .venv
   source .venv/bin/activate  # on Windows: .venv\Scripts\activate
   pip install -r requirements.txt

2. Run the app:

   python main.py

3. Open http://localhost:5000/calculator in your browser.

## Quick start (Docker)

Build the image:

  docker build -t flask-calc:latest .

Run the container:

  docker run -p 5000:5000 flask-calc:latest

Then open http://localhost:5000/calculator

## Quick start (docker-compose)

If you prefer docker-compose (there is a `docker-compose.yaml` included), just:

  docker compose up --build

## Endpoints
- GET / => simple welcome message
- GET /health => returns `OK` (used by Docker healthcheck)
- GET /calculator, POST /calculator => calculator UI and form
- GET /add/:a/:b, /subtract/:a/:b, /multiply/:a/:b, /divide/:a/:b => basic API-style operations

## Notes and troubleshooting
- The app saves calculation history to a `history/history.txt` file created at runtime in the container or local working directory.
- For production use, do not use the default secret key. Set `SECRET_KEY` environment variable.
- If the Docker healthcheck fails, confirm `curl` is available inside the image (the Dockerfile installs it).

