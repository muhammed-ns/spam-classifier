import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score
import re
import pickle

# ==========================================
# 1. Load the Data
# ==========================================
print("Loading dataset...")
try:
    # Try reading with default UTF-8 first, skipping bad lines
    df = pd.read_csv('spam.csv', encoding='utf-8', on_bad_lines='skip')
    print("Dataset loaded successfully (UTF-8).")
except UnicodeDecodeError:
    # If standard UTF-8 fails, try latin-1 (common for Excel/Windows CSVs)
    print("UTF-8 failed. Trying 'latin-1' encoding...")
    try:
        df = pd.read_csv('spam.csv', encoding='latin-1', on_bad_lines='skip')
        print("Dataset loaded successfully (Latin-1).")
    except Exception as e:
        print(f"Error loading dataset: {e}")
        exit()
except Exception as e:
    print(f"Unexpected error loading dataset: {e}")
    exit()

print(f"{len(df)} valid messages found.")

# ==========================================
# 2. Text Preprocessing
# ==========================================
def preprocess_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z0-9\s]', '', text)
    return text

print("Preprocessing text...")
df['clean_message'] = df['message'].apply(preprocess_text)
df['label_num'] = df['label'].map({'ham': 0, 'spam': 1})

# ==========================================
# 3. Vectorization
# ==========================================
print("Vectorizing...")
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(df['clean_message'])
y = df['label_num']

# ==========================================
# 4. Split Data
# ==========================================
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# ==========================================
# 5. Train the Model
# ==========================================
print("Training Naive Bayes model...")
model = MultinomialNB()
model.fit(X_train, y_train)

# ==========================================
# 6. Evaluate
# ==========================================
predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)
print(f"Model Accuracy: {accuracy * 100:.2f}%")

# ==========================================
# 7. Save Model & Vectorizer
# ==========================================
print("Saving model artifacts...")
with open('spam_model.pkl', 'wb') as f:
    pickle.dump(model, f)
    
with open('vectorizer.pkl', 'wb') as f:
    pickle.dump(vectorizer, f)

print("Done! Model saved to 'spam_model.pkl' and 'vectorizer.pkl'")
