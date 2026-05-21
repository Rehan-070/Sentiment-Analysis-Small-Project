# app.py - Flask backend for Simple Sentiment Analyzer

from flask import Flask, render_template, request, jsonify
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

# Initialize Flask app
app = Flask(__name__)

# Initialize VADER sentiment analyzer
analyzer = SentimentIntensityAnalyzer()

@app.route('/')
def index():
    # Render the main page
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    # Get text from the request
    data = request.get_json()
    text = data.get('text', '').strip()

    if not text:
        return jsonify({'error': 'Please enter some text.'}), 400

    # Run VADER sentiment analysis
    scores = analyzer.polarity_scores(text)
    compound = scores['compound']

    # Classify sentiment based on compound score
    if compound >= 0.05:
        sentiment = 'Positive'
    elif compound <= -0.05:
        sentiment = 'Negative'
    else:
        sentiment = 'Neutral'

    return jsonify({
        'sentiment': sentiment,
        'compound': round(compound, 4)
    })

if __name__ == '__main__':
    app.run(debug=True)
