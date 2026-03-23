import pandas as pd

def load_data(path):
    return pd.read_csv(path)

def encode_column(df, col, mapping):
    df[col] = df[col].map(mapping)
    return df

def preprocess_data(df):
    df = df.copy()

    if "Unnamed: 0" in df.columns:
        df.drop(columns=["Unnamed: 0"], inplace=True)

    df["Saving accounts"].fillna("unknown", inplace=True)
    df["Checking account"].fillna("unknown", inplace=True)

    df["credit_per_month"] = df["Credit amount"] / df["Duration"]

    if "Risk" not in df.columns:
        df["Risk"] = df["Credit amount"].apply(lambda x: 1 if x > 5000 else 0)

    sex_map = {"male": 1, "female": 0}
    housing_map = {"own": 2, "rent": 1, "free": 0}
    saving_map = {"little": 0, "moderate": 1, "quite rich": 2, "rich": 3, "unknown": 4}
    checking_map = {"little": 0, "moderate": 1, "rich": 2, "unknown": 3}
    purpose_map = {
        "radio/TV": 0,
        "education": 1,
        "furniture/equipment": 2,
        "car": 3,
        "business": 4
    }

    df = encode_column(df, "Sex", sex_map)
    df = encode_column(df, "Housing", housing_map)
    df = encode_column(df, "Saving accounts", saving_map)
    df = encode_column(df, "Checking account", checking_map)
    df = encode_column(df, "Purpose", purpose_map)

    return df