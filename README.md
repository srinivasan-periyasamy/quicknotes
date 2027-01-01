# QuickNotes

A simple REST API built with Python and Flask for managing notes.

## Features

- Health check endpoint
- Create notes
- List notes
- Reject empty notes
- Automated tests using pytest

## Requirements

- Python 3
- pip
- Virtual environment

## Installation

Clone the repository:

    git clone git@github.com:srinivasan-periyasamy/quicknotes.git

Enter the project:

    cd quicknotes

Create a virtual environment:

    python3 -m venv .venv

Activate it:

    source .venv/bin/activate

Install dependencies:

    pip install -r requirements.txt
    pip install -r requirements-dev.txt

## Run the application

    APP_VERSION=0.1 python app.py

The application listens on port 8000.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | Check application health |
| GET | /notes | List notes |
| POST | /notes | Create a note |

## Run tests

    pytest -v

## Project Status

Learning project for practising Git, Linux, Python, Docker and CI/CD.
