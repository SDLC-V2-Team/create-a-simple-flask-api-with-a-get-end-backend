# Simple Flask API

## Description

A minimal Flask API that exposes two endpoints:
- `GET /` – returns `Hello World`
- `GET /health` – returns `200 OK` with an empty body

## Requirements

- Python 3.12+
- pip

## Setup

```bash
pip install -r requirements.txt
```

## Running

```bash
python run.py
```

The server runs on port 5000.

## Testing

```bash
pytest
```

## Docker

```bash
docker build -t flask-api .
docker run -p 5000:5000 flask-api
```
