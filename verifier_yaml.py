"""Verifie les fichiers YAML du TP11 avec le SDK Azure ML."""
import logging
import re

from azure.ai.ml import (
    load_compute,
    load_data,
    load_environment,
    load_job,
    load_online_deployment,
    load_online_endpoint,
)

logging.disable(logging.WARNING)

FICHIERS = [
    ("compute.yml", load_compute, "name size min_instances max_instances"),
    ("data.yml", load_data, "name version type"),
    ("env.yml", load_environment, "name version image"),
    ("job.yml", load_job, "type compute environment experiment_name"),
    ("job-v2.yml", load_job, "display_name max_depth"),
    ("endpoint.yml", load_online_endpoint, "name auth_mode"),
    ("deploy-bleu.yml", load_online_deployment, "name model instance_type instance_count"),
    ("deploy-vert.yml", load_online_deployment, "name model instance_type instance_count"),
]


def raison(texte):
    champ = re.search(r'"(\w+)":\s*\[\s*"Unknown field', texte)
    if champ:
        return f"champ inconnu : {champ.group(1)}"

    valeur = re.search(
        r"Value '([^']+)' passed is not in set \[([^\]]+)\]",
        texte.replace("\\", ""),
    )
    if valeur:
        return f"valeur '{valeur.group(1)}' refusee, attendu : {valeur.group(2)}"

    autre = re.search(r'"(\w+)":\s*\[\s*"([^"]+)"', texte)
    if autre:
        return f"{autre.group(1)} : {autre.group(2)}"

    return texte.splitlines()[0][:100] if texte else "erreur sans detail"


def lire(objet, champ):
    if champ == "max_depth":
        return objet._to_dict()["inputs"]["max_depth"]
    return getattr(objet, champ)


erreurs = 0
for fichier, charger, champs in FICHIERS:
    try:
        objet = charger(source=f"azure/{fichier}")
        valeurs = " ".join(f"{champ}={lire(objet, champ)}" for champ in champs.split())
        print(f"{fichier:16} OK      {valeurs}")
    except Exception as erreur:
        erreurs += 1
        print(f"{fichier:16} ERREUR {raison(str(erreur))}")

if erreurs:
    print(f"{erreurs} fichier(s) a corriger AVANT toute commande az ml")
else:
    print("aucune erreur : 8 fichiers valides")
