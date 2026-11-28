# Rotina diária: 1 artigo novo por doença

Site: www.neurosurgery.one (Cloudflare Pages, projeto `neurosurgery-one`, publica sozinho a cada push em `main`, pasta `site/`).

## Passos

1. Data de hoje (fuso America/Sao_Paulo) = `HOJE`, no formato AAAA-MM-DD.
2. Para cada doença, busque no PubMed um estudo recente (últimos 60 dias, de preferência meta-análise, ensaio randomizado ou série grande) que **ainda não esteja** em `gerador/dados/referencias.json`:
   - schwannoma vestibular → arquivo `schwannoma`
   - meningiomas → `meningiomas`
   - neuralgia do trigêmeo → `neuralgia`
   - espasmo hemifacial → `espasmo`
   - hidrocefalia / ETV / derivação → `hidrocefalia`
3. Leia o resumo (abstract) do estudo e escreva um artigo para pacientes, em linguagem simples, sem exagerar os resultados. Use só números que estão no resumo.
4. Português: acrescente um `dict(...)` ao final da lista `A` em `gerador/artigos/pt_<arquivo>.py` com
   `id` (slug sem acento, único), `data=HOJE`, `tag`, `doi`, `titulo`, `resumo`, `pontos` (3 itens),
   `numeros` (2 ou 3 pares valor/legenda), `secoes` (2 pares: "O que o estudo fez?" e "O que isso significa para você?").
   A lista é ordenada por data no build, então a posição não importa.
5. Traduções com o **mesmo `id`** (sem `data` e sem `doi`): acrescente ao final da lista `A` em
   `gerador/artigos/en_<arquivo>.py`, `es_<arquivo>.py` e `de_<arquivo>.py`.
   Siga o estilo dos artigos já existentes em cada idioma (títulos das seções, uso de vírgula decimal em ES/DE).
6. Acrescente a referência em `gerador/dados/referencias.json`: chave = DOI, com `autor` ("Sobrenome et al."), `titulo`, `revista` (abreviada), `ano`, `pmid`.
7. Rode `python3 gerador/build.py`. Confira que cada idioma mostra 5 artigos a mais que ontem e que não aparece aviso de arquivo faltando.
8. Commit em `main` com a mensagem `Artigos de HOJE` e push. O Cloudflare publica em cerca de 1 minuto.

## Regras

- Nunca invente estudo, número ou DOI. Se não houver estudo novo adequado para uma doença, pule essa doença hoje.
- Não dê conselho médico individual. Termine sempre orientando a conversar com a equipe médica.
- O nome do autor do site aparece só no rodapé (já está no modelo); não o acrescente aos artigos.
