## Run Streamlit dashboard
pip install -r requirements.txt
streamlit run src/streamlit_app.py

## Run FastAPI service (development)
uvicorn src.fastapi_app:app --reload --host 0.0.0.0 --port 8000

## Docker
docker build -t webthreat-api .
docker run -p 8000:8000 webthreat-api
