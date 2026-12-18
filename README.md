# Heart Disease Prediction API

FastAPI + Docker ML deployment serving binary heart disease predictions.

## Endpoints
- `GET /health` — Health check
- `GET /info` — Model type and expected input features
- `POST /predict` — Returns `heart_disease` (`true`/`false`) and probability

## Run Locally with Docker
```bash
docker-compose build
docker-compose up
