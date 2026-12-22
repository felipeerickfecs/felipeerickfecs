"""Busca empresas sem site no Google Maps pela Apify e grava dados/leads.csv."""
import csv, json, os, time, urllib.request
from pathlib import Path

API = "https://api.apify.com/v2/"
BUSCAS = {"ar-condicionado": ["instalação de ar condicionado", "manutenção de ar condicionado"],
          "turismo": ["passeios turísticos", "transfer turístico"]}
TETO_USD = 2.4  # por nicho; os dois ficam abaixo dos US$ 5 grátis


def buscar(termos):
    corpo = {"searchStringsArray": termos, "locationQuery": "Maceió, Alagoas, Brasil",
             "maxCrawledPlacesPerSearch": 60, "language": "pt-BR",
             "website": "withoutWebsite", "skipClosedPlaces": True}
    run = chamar(f"acts/compass~crawler-google-places/runs?maxTotalChargeUsd={TETO_USD}", corpo)["data"]
    while run["status"] in ("READY", "RUNNING", "TIMING-OUT", "ABORTING"):
        time.sleep(5)
        run = chamar(f"actor-runs/{run['id']}?waitForFinish=60")["data"]
    print("busca:", run["status"], "custo US$", run.get("usageTotalUsd"))
    return chamar(f"datasets/{run['defaultDatasetId']}/items?clean=true")


def chamar(caminho, corpo=None):
    cab = {"Content-Type": "application/json"}
    if os.environ.get("APIFY_TOKEN"):
        cab["Authorization"] = "Bearer " + os.environ["APIFY_TOKEN"]
    dados = json.dumps(corpo).encode() if corpo else None
    with urllib.request.urlopen(urllib.request.Request(API + caminho, dados, cab), timeout=120) as r:
        return json.load(r)


def limpar(itens, nicho, vistos):
    for x in itens:
        fone = x.get("phoneUnformatted") or ""
        if x.get("website") or not fone or fone in vistos:
            continue
        vistos.add(fone)
        yield {"nicho": nicho, "nome": x.get("title"), "telefone": fone,
               "nota": x.get("totalScore"), "avaliacoes": x.get("reviewsCount"),
               "bairro": x.get("neighborhood"), "maps": x.get("url")}


if __name__ == "__main__":
    destino = Path(__file__).parent / "dados" / "leads.csv"
    destino.parent.mkdir(exist_ok=True)
    vistos, linhas = set(), []
    for nicho, termos in BUSCAS.items():
        linhas += limpar(buscar(termos), nicho, vistos)
        with destino.open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, ["nicho", "nome", "telefone", "nota", "avaliacoes", "bairro", "maps"])
            w.writeheader()
            w.writerows(linhas)
        print(nicho, "ok, total:", len(linhas))
