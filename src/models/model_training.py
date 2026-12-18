
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report
)

from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier


def prepare_data(df, target_column="Churn"):
    """Separate input features and target variable."""

    if target_column not in df.columns:
        raise ValueError(f"Target column '{target_column}' not found.")

    X = df.drop(columns=[target_column])
    y = df[target_column]

    # Keep numeric features for this initial implementation.
    X = X.select_dtypes(include=["number"]).copy()

    return X, y


def build_models():
    """Define the three churn classification models."""

    models = {
        "Logistic Regression": Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
            ("model", LogisticRegression(max_iter=1000))
        ]),

        "Decision Tree": Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("model", DecisionTreeClassifier(random_state=42))
        ]),

        "Random Forest": Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("model", RandomForestClassifier(
                n_estimators=100,
                random_state=42,
                n_jobs=-1
            ))
        ])
    }

    return models


def train_and_evaluate(df, target_column="Churn"):
    """Train models and calculate evaluation metrics."""

    X, y = prepare_data(df, target_column)

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    results = []
    trained_models = {}

    for name, model in build_models().items():

        model.fit(X_train, y_train)
        predictions = model.predict(X_test)

        metrics = {
            "Model": name,
            "Accuracy": accuracy_score(y_test, predictions),
            "Precision": precision_score(
                y_test, predictions, average="weighted", zero_division=0
            ),
            "Recall": recall_score(
                y_test, predictions, average="weighted", zero_division=0
            ),
            "F1 Score": f1_score(
                y_test, predictions, average="weighted", zero_division=0
            )
        }

        results.append(metrics)
        trained_models[name] = model

        print(f"\n{name}")
        print(classification_report(y_test, predictions, zero_division=0))

    return pd.DataFrame(results), trained_models


if __name__ == "__main__":
    print("Banking Customer Churn - Model Training Module")
    print("Import train_and_evaluate() to train the models.")
