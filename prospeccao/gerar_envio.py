"""Gera dados/envio.html: todos os leads com celular, cada um com o link do WhatsApp e a mensagem pronta."""
import csv, html, re
from pathlib import Path
from urllib.parse import quote

D = Path(__file__).parent / "dados"
DO_RAMO = {"ar-condicionado": r"refrig|condicionado|clim|frio|arcon|\bar\b|air|\bmr\b",
           "turismo": r"tur|tour|transfer|recept|b[uú]g+y|passeio|viag|viaj|excurs|jangad|trip"}
OFERTA = {"ar-condicionado": "um site simples, para quem procura ar-condicionado em Maceió achar vocês e chamar no WhatsApp",
          "turismo": "um site simples, para o turista ver os passeios e reservar pelo WhatsApp"}


def mensagem(x):
    nota = float(x["nota"] or 0)
    elogio = (f", com nota {x['nota']} em {x['avaliacoes']} avaliações"
              if nota >= 4.5 and int(x["avaliacoes"] or 0) >= 10 else "")
    return (f"Oi! Aqui é o Felipe, da Lucky Systems. Vi a {x['nome']} no Google{elogio}, e não achei um site de vocês. "
            f"Posso te mostrar uma ideia de {OFERTA[x['nicho']].removeprefix('um ')}? Se preferir não receber, é só avisar.")


leads = list(csv.DictReader((D / "leads.csv").open(encoding="utf-8")))
bons = [x for x in leads if re.fullmatch(r"\+?55829\d{8}", x["telefone"])
        and re.search(DO_RAMO[x["nicho"]], x["nome"], re.I)]
bons.sort(key=lambda x: int(x["avaliacoes"] or 0), reverse=True)
# intercala os dois nichos para comparar qual responde melhor
a, t = ([x for x in bons if x["nicho"] == n] for n in DO_RAMO)
fila = [x for par in zip(a, t) for x in par] + a[len(t):] + t[len(a):]
linhas = []
for i, x in enumerate(fila):
    if i % 10 == 0:
        linhas.append(f"<h2>Lote {i // 10 + 1}</h2>")
    link = f"https://wa.me/{x['telefone'].lstrip('+')}?text={quote(mensagem(x))}"
    linhas.append(f'<p><label><input type="checkbox" id="{html.escape(x["telefone"])}"> '
                  f'<a href="{link}" target="_blank" rel="noopener">{html.escape(x["nome"])}</a></label> '
                  f'<small>{x["nicho"]}</small></p>')
(D / "envio.html").write_text(
    '<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
    f'<title>Envio</title><body style="font:16px system-ui;max-width:640px;margin:auto;padding:16px"><h1>{len(fila)} contatos</h1>'
    '<p>Clique no nome: o WhatsApp abre com a mensagem pronta. Marque quem já recebeu.</p>' + "".join(linhas) +
    "<script>for(const c of document.querySelectorAll('input')){try{c.checked=!!localStorage[c.id];"
    "c.onchange=()=>c.checked?localStorage[c.id]=1:delete localStorage[c.id]}catch{}}</script>", encoding="utf-8")
print(len(fila), "contatos |", len(a), "ar |", len(t), "turismo | total raspado", len(leads))
print("fora por nome:", [x["nome"] for x in leads if re.fullmatch(r"\+?55829\d{8}", x["telefone"]) and x not in bons][:40])
