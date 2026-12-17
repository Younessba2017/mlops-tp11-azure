import json
import random
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import requests

DEPLOIEMENTS = {
    "bleu": "http://127.0.0.1:5011",
    "vert": "http://127.0.0.1:5012",
}
ENTETE_DEPLOIEMENT = "azureml-model-deployment"


class Routeur(BaseHTTPRequestHandler):
    def do_POST(self):
        with open("local/trafic.json", encoding="ascii") as fichier:
            trafic = json.load(fichier)

        nom = self.headers.get(ENTETE_DEPLOIEMENT)
        if nom not in DEPLOIEMENTS:
            noms = [nom for nom in DEPLOIEMENTS if trafic.get(nom, 0) > 0]
            nom = random.choices(noms, weights=[trafic[nom] for nom in noms])[0]

        corps = self.rfile.read(int(self.headers["Content-Length"]))
        debut = time.perf_counter()
        reponse = requests.post(
            DEPLOIEMENTS[nom] + "/score",
            data=corps,
            headers={"Content-Type": "application/json"},
            timeout=10,
        )
        duree = (time.perf_counter() - debut) * 1000
        print(f"{nom:4} {reponse.status_code} {duree:6.1f} ms", flush=True)

        self.send_response(reponse.status_code)
        self.send_header("Content-Type", "application/json")
        self.send_header(ENTETE_DEPLOIEMENT, nom)
        self.end_headers()
        self.wfile.write(reponse.content)

    def log_message(self, *args):
        pass


print("Repartiteur en ecoute sur http://127.0.0.1:5010", flush=True)
ThreadingHTTPServer(("127.0.0.1", 5010), Routeur).serve_forever()
