
import pandas as pd
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

# 1. Load dataset

data = pd.read_csv("questions.csv")

# 2. Separate questions and difficulty labels

X = data["question"]
y = data["difficulty"]

# 3. Create machine learning pipeline

model = Pipeline([
    ("tfidf", TfidfVectorizer(
        lowercase=True,
        ngram_range=(1, 2)
    )),

    ("classifier", LogisticRegression(
        max_iter=1000,
        class_weight="balanced"
    ))
])

# 4. Train the model

model.fit(X, y)

print("Model training completed!")

# 5. Test with a new question

new_question = [
    "Calculate the acceleration of an object "
    "using Newton's second law."
]

prediction = model.predict(new_question)

print("Question:", new_question[0])
print("Predicted difficulty:", prediction[0])
# 6. Save the trained model

joblib.dump(model, "difficulty_model.pkl")

print("Model saved successfully!")