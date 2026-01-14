# 📧 AI Spam Classifier

A full-stack AI web application that detects spam messages (SMS & Email) using Naive Bayes and TF-IDF.

## 🚀 Features
- **Real AI Model**: Trained on thousands of real spam messages.
- **Accuracy**: ~98% accuracy on test data.
- **Frontend**: Modern HTML/CSS/JS interface.
- **Backend**: Lightweight Flask API.

## 🛠️ Tech Stack
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Backend**: Python, Flask
- **AI/ML**: Scikit-learn, Pandas, NumPy

## 📦 Setup & Installation

1. **Install Python Libraries**
   ```bash
   pip install -r requirements.txt
   ```

2. **Train the Model**
   Generate the `spam_model.pkl` and `vectorizer.pkl` files:
   ```bash
   python train_model.py
   ```

3. **Start the API Server**
   ```bash
   python app.py
   ```

4. **Run the App**
   Open `index.html` in your browser.

## 📂 Project Structure
- `train_model.py`: Script to train and save the AI model.
- `app.py`: Flask server that hosts the `/predict` API.
- `script.js`: Frontend logic that calls the API.
- `spam.csv`: The dataset used for training.
