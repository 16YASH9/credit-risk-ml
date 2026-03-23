import pickle
import os
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

from src.preprocess import load_data, preprocess_data

def train_model(data_path):
    df = load_data(data_path)
    df = preprocess_data(df)

    X = df.drop("Risk", axis=1)
    y = df["Risk"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = RandomForestClassifier(n_estimators=100, max_depth=5)
    model.fit(X_train, y_train)

    os.makedirs("models", exist_ok=True)

    with open("models/classifier.pkl", "wb") as f:
        pickle.dump(model, f)

    print("Model trained and saved!")