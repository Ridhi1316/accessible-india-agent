# Accessible India Agent


An accessibility-focused multi-agent demo: voice & document assist, form filling and task automation.


## Quick start (dev)
1. Create virtual env and install:
```bash
python -m venv venv
source venv/bin/activate # Windows: venv\Scripts\activate
pip install -r requirements.txt
```
## Run FastAPI backend
uvicorn main:app --reload --port 8000

## Start Streamlit UI (in separate terminal):
streamlit run ui/app.py

