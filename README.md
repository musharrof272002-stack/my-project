# Simple Details Web App

A very simple web app using:
- HTML frontend (Flask template)
- Python backend (Flask)
- MongoDB database

## 1. Install dependencies

```bash
pip install -r requirements.txt
```

## 2. Start MongoDB

Make sure MongoDB is running locally at:

```text
mongodb://localhost:27017/
```

If needed, change `MONGO_URI` in `app.py`.

## 3. Run app

```bash
python app.py
```

Open in browser:

```text
http://127.0.0.1:5000
```
