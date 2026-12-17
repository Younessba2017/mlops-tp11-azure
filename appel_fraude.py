import argparse
from collections import Counter
from statistics import median
from time import perf_counter

import requests

parser = argparse.ArgumentParser()
parser.add_argument("url")
parser.add_argument("--cle")
parser.add_argument("--n", type=int, default=1)
parser.add_argument("--deploiement")
parser.add_argument("--montant", type=float, default=1800.0)
args = parser.parse_args()

entetes = {"Content-Type": "application/json"}
if args.cle:
    entetes["Authorization"] = f"Bearer {args.cle}"
if args.deploiement:
    entetes["azureml-model-deployment"] = args.deploiement

corps = {
    "input_data": {
        "columns": ["montant", "anciennete", "freq_24h", "nuit"],
        "index": [0],
        "data": [[args.montant, 30, 4, 1]],
    }
}

compte = Counter()
durees = []
for _ in range(args.n):
    debut = perf_counter()
    reponse = requests.post(args.url, json=corps, headers=entetes, timeout=30)
    durees.append((perf_counter() - debut) * 1000)
    deploiement = reponse.headers.get("azureml-model-deployment", "?")
    compte[(reponse.status_code, deploiement)] += 1

print("reponses (code, deploiement) :", dict(sorted(compte.items())))
if reponse.ok:
    print("probabilite de fraude de Mme Benali :", round(reponse.json()[0][1], 4))
else:
    print("derniere reponse :", reponse.status_code, reponse.text[:200])
print(f"latence vue du client : mediane {median(durees):.0f} ms sur {args.n} appel(s)")
