# Rasa POC - Run Guide and Postman

## Prerequisites
- Python 3.10
- macOS/Linux shell

## Setup
```bash
cd /Users/ashutosh/rasa_poc
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Train (optional if a model already exists)
```bash
source venv/bin/activate
rasa train
```

## Run
Open two terminals.

Terminal 1 – Action server:
```bash
cd /Users/ashutosh/rasa_poc
source venv/bin/activate
python -m rasa_sdk.endpoint --actions rasa_poc.actions.actions
```

Terminal 2 – Rasa server (loads latest model):
```bash
cd /Users/ashutosh/rasa_poc
source venv/bin/activate
rasa run --enable-api --port 5005 --model models/$(ls -t models/*.tar.gz | head -1) --cors "*"
```

## Quick cURL Test
```bash
# Status
curl http://localhost:5005/status

# Talk to bot
curl -X POST http://localhost:5005/webhooks/rest/webhook \
  -H "Content-Type: application/json" \
  -d '{"sender":"u","message":"Hello"}'
```

## Postman
Import `POSTMAN_COLLECTION.json` into Postman:
- In Postman, click Import → Upload Files → select `POSTMAN_COLLECTION.json` → Import
- Use the requests under the “Rasa POC” collection

### Endpoints
- GET `http://localhost:5005/status` – server/model status
- POST `http://localhost:5005/webhooks/rest/webhook` – send user messages

## Notes
- Action server runs on `http://localhost:5055`
- If you change NLU/rules/domain, retrain with `rasa train`

