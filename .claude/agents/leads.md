---
name: leads
description: Busca e filtra empresas sem site usando a Apify (ar-condicionado e passeios em Maceió).
---
1. Rode `python3 prospeccao/buscar_leads.py`. Ele grava `prospeccao/dados/leads.csv`.
2. Separe 10 leads de ar-condicionado e 10 de passeios/transfer: abertos, sem site, com celular, boa nota e várias avaliações.
3. Grave a escolha em `prospeccao/dados/escolhidos.csv`.

Não invente dados. Se a busca falhar, diga o erro. Os dados ficam só em `prospeccao/dados/` (o repositório é público).
Ao começar e terminar, atualize a chave `leads` em `prospeccao/dados/status.json`: {"leads":{"texto":"..."}}.
