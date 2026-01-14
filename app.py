from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import re

app = Flask(__name__)
CORS(app)  # Enable CORS so frontend can communicate with backend

# Load Model & Vectorizer
print("Loading model items...")
try:
    with open('spam_model.pkl', 'rb') as f:
        model = pickle.load(f)
    with open('vectorizer.pkl', 'rb') as f:
        vectorizer = pickle.load(f)
    print("Model loaded successfully!")
except FileNotFoundError:
    print("Error: Model files not found. Run 'train_model.py' first.")
    exit()

def preprocess_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z0-9\s]', '', text)
    return text

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    
    if not data or 'message' not in data:
        return jsonify({'error': 'No message provided'}), 400
        
    message = data['message']
    msg_type = data.get('type', 'Message')
    
    # 1. Preprocess
    clean_msg = preprocess_text(message)
    
    # 2. Vectorize
    msg_vector = vectorizer.transform([clean_msg])
    
    # 3. Predict
    prediction = model.predict(msg_vector)[0]
    prob = model.predict_proba(msg_vector)[0]
    
    # 4. Prepare Result
    result_label = "SPAM ❌" if prediction == 1 else "NOT SPAM ✅"
    confidence = round(prob[prediction] * 100, 2)
    
    return jsonify({
        'result': result_label,
        'confidence': confidence,
        'type': msg_type
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
