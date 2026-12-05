# Rotina diária: 1 artigo novo por doença

Site: www.neurosurgery.one (Cloudflare Pages, projeto `neurosurgery-one`, publica sozinho a cada push em `main`, pasta `site/`).

## Passos

1. Data de hoje (fuso America/Sao_Paulo) = `HOJE`, no formato AAAA-MM-DD.
   Hora atual no mesmo fuso = `AGORA`, no formato HH:MM (por exemplo `TZ=America/Sao_Paulo date +%H:%M`, logo antes do commit).
2. Para cada doença, busque no PubMed um **estudo de boa qualidade** que **ainda não esteja** em `gerador/dados/referencias.json`.
   A qualidade vem antes da data (orientação do Dr. Montibeller, 30/11/2026): prefira meta-análises, ensaios randomizados, grandes séries e diretrizes.
   Comece pelos últimos 60 dias; se não houver nada bom, use a literatura anterior, inclusive trabalhos clássicos e de referência, mesmo que mais antigos.
   Evite relatos de caso, estudos pequenos de um só centro e estudos só de laboratório ou em animais.
   Em estudos mais antigos, diga no texto o ano da publicação (por exemplo, "um estudo publicado em 2019") e não os apresente como novidade.
   Arquivos por doença:
   - schwannoma vestibular → arquivo `schwannoma`
   - meningiomas → `meningiomas`
   - neuralgia do trigêmeo → `neuralgia`
   - espasmo hemifacial → `espasmo`
   - hidrocefalia / ETV / derivação → `hidrocefalia`
3. Leia o resumo (abstract) do estudo e escreva um artigo para pacientes, em linguagem simples, sem exagerar os resultados. Use só números que estão no resumo.
   Tom: meio-termo entre o leigo e o técnico (orientação do Dr. Montibeller, 03/12/2026). Linguagem totalmente leiga
   enfraquece o texto; jargão sem explicação afasta o paciente. Use o nome médico correto de acessos, estruturas e
   complicações (por exemplo "craniotomia retrossigmoide", "trombose de seio venoso", "estenose", "hipertensão intracraniana",
   "tratamento endovascular") e explique-o em poucas palavras na primeira vez que aparecer.
   Não troque o termo técnico por perífrases vagas como "cirurgia por trás da orelha" ou "grandes veias do cérebro",
   mas também não empilhe termos técnicos sem explicação.
   O título deve dizer o achado principal com a terminologia correta, como faria um neurocirurgião falando com um paciente bem informado.
   Seja fiel ao escopo do estudo (por exemplo, se a revisão inclui todas as cirurgias da fossa posterior, não diga que é só sobre schwannoma).
4. Português: acrescente um `dict(...)` ao final da lista `A` em `gerador/artigos/pt_<arquivo>.py` com
   `id` (slug sem acento, único), `data=HOJE`, `hora=AGORA`, `tag`, `doi`, `titulo`, `resumo`, `pontos` (3 itens),
   `numeros` (2 ou 3 pares valor/legenda), `secoes` (2 pares: "O que o estudo fez?" e "O que isso significa para você?").
   A lista é ordenada por data no build, então a posição não importa.
5. Traduções com o **mesmo `id`** (sem `data`, `hora` e `doi`; o build copia do português): acrescente ao final da lista `A` em
   `gerador/artigos/en_<arquivo>.py`, `es_<arquivo>.py` e `de_<arquivo>.py`.
   Siga o estilo dos artigos já existentes em cada idioma (títulos das seções, uso de vírgula decimal em ES/DE).
6. Acrescente a referência em `gerador/dados/referencias.json`: chave = DOI, com `autor` ("Sobrenome et al."), `titulo`, `revista` (abreviada), `ano`, `pmid`.
7. Rode `python3 gerador/build.py`. Confira que cada idioma mostra 5 artigos a mais que ontem e que não aparece aviso de arquivo faltando.
8. Commit em `main` com a mensagem `Artigos de HOJE` e push. O Cloudflare publica em cerca de 1 minuto.

## Regras

- A data e a hora de publicação vão para a página (visível e nos dados estruturados para o Google, com fuso -03:00) e para o `sitemap.xml`. Se revisar um artigo já publicado, acrescente `modificado="AAAA-MM-DD HH:MM"` em vez de mudar `data` ou `hora`.
- Nunca invente estudo, número ou DOI. Se não houver estudo novo adequado para uma doença, pule essa doença hoje.
- Não dê conselho médico individual. Termine sempre orientando a conversar com a equipe médica.
- O nome do autor do site aparece só no rodapé (já está no modelo); não o acrescente aos artigos.
- Publique só conteúdo pronto: nada de "em breve", espaço reservado ou item anunciado que ainda não existe.
