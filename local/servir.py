import sys

import mlflow.pyfunc
import pandas as pd
import uvicorn
from fastapi import FastAPI

version = sys.argv[1]
port = int(sys.argv[2])
modele = mlflow.pyfunc.load_model(f"models:/detection-fraude/{version}")
app = FastAPI(title=f"detection-fraude v{version}")


@app.get("/health")
def health():
    return {"statut": "ok", "version_modele": version}


@app.post("/score")
def score(corps: dict):
    entree = corps["input_data"]
    donnees = pd.DataFrame(entree["data"], columns=entree["columns"])
    return modele.predict(donnees).tolist()


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=port)
