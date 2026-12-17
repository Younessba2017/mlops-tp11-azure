import argparse

import mlflow
import mlflow.sklearn
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import f1_score, precision_score, recall_score
from sklearn.model_selection import train_test_split

parser = argparse.ArgumentParser()
parser.add_argument("--data", required=True)
parser.add_argument("--n_estimators", type=int, default=300)
parser.add_argument("--max_depth", type=int, default=12)
parser.add_argument("--sortie_modele")
parser.add_argument("--nom_registre")
args = parser.parse_args()

df = pd.read_csv(args.data)
X, y = df.drop(columns="fraude"), df["fraude"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)

modele = RandomForestClassifier(
    n_estimators=args.n_estimators,
    max_depth=args.max_depth,
    random_state=42,
)
modele.fit(X_train, y_train)

predictions = modele.predict(X_test)
benali = pd.DataFrame([
    {"montant": 1800.0, "anciennete": 30, "freq_24h": 4, "nuit": 1}
])
proba_benali = float(modele.predict_proba(benali)[0, 1])
f1 = f1_score(y_test, predictions)

options = {
    "input_example": X_test.iloc[:3],
    "pyfunc_predict_fn": "predict_proba",
    "skops_trusted_types": ["sklearn.tree._tree.Tree"],
}

with mlflow.start_run():
    mlflow.log_params({
        "n_estimators": args.n_estimators,
        "max_depth": args.max_depth,
    })
    mlflow.log_metrics({
        "f1": f1,
        "precision": precision_score(y_test, predictions),
        "recall": recall_score(y_test, predictions),
        "proba_benali": proba_benali,
    })

    if args.sortie_modele:
        mlflow.sklearn.save_model(modele, args.sortie_modele, **options)
    else:
        mlflow.sklearn.log_model(
            modele, name="model", registered_model_name=args.nom_registre, **options
        )

print("F1 =", round(f1, 4), "| proba Mme Benali =", round(proba_benali, 4))
