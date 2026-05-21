# Simple Sentiment Analyzer

A beginner-friendly Flask web app that analyzes the sentiment of any text using the VADER sentiment analyzer.

## Setup & Run

### 1. Navigate to the project folder
```
cd project
```

### 2. Create a virtual environment (optional but recommended)
```
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies
```
pip install -r requirements.txt
```

### 4. Run the app
```
python app.py
```

### 5. Open in browser
```
http://127.0.0.1:5000
```

## Classification Rules

| Compound Score     | Sentiment |
|--------------------|-----------|
| >= 0.05            | Positive  |
| <= -0.05           | Negative  |
| between -0.05/0.05 | Neutral   |
