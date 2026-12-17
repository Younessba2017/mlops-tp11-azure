"""Estime le cout de calcul de plusieurs scenarios Azure ML."""

DS3_V2 = 0.272
DS3_V2_BASSE = 0.054
NC6S_V3 = 3.823
CREDIT = 100.0

scenarios = [
    ("TP11 : 2 jobs de 30 min + bleu 3 h + vert 1 h", (0.5 + 0.5 + 3 + 1) * DS3_V2),
    ("Les 2 memes jobs en priorite basse", (0.5 + 0.5) * DS3_V2_BASSE),
    ("Cluster min_instances=0, 20 jobs de 30 min / mois", 20 * 0.5 * DS3_V2),
    ("Cluster min_instances=1 laisse allume un mois", 730 * DS3_V2),
    ("Endpoint oublie un mois (1 instance DS3_v2)", 730 * DS3_V2),
    ("Bleu + vert oublies un mois", 2 * 730 * DS3_V2),
    ("Une heure de GPU NC6s_v3", NC6S_V3),
]

for nom, cout in scenarios:
    print(f"{nom:52} {cout:8.2f} USD   ({cout / CREDIT:6.1%} du credit)")
