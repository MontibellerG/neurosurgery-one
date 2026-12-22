# Rotina diária: no máximo 1 artigo novo por dia

**Regra do Dr. Montibeller (13/12/2026):** publique **no máximo 1 artigo por dia, somando todas as doenças**, e só quando houver um estudo realmente relevante (meta-análise, ensaio randomizado, grande série, diretriz ou trabalho clássico). Se hoje não houver estudo assim, **não publique nada** e encerre a rotina sem commit. Vale mais um artigo forte por semana do que cinco fracos por dia. Reavaliação em março de 2027, junto com os artigos do gmontibeller.com.

**Pausa em hidrocefalia (Dr. Montibeller, 22/12/2026):** não publique artigos novos sobre hidrocefalia, ETV ou derivação
até o Dr. pedir para retomar. Escolha só entre as outras quatro doenças. As páginas de hidrocefalia que já estão no site continuam como estão.

**Estas duas regras valem mais que o texto antigo da tarefa agendada**, que ainda fala em "um artigo novo por doença (5 doenças)": publique 1 artigo no máximo, e no resumo final diga qual foi a doença escolhida.

Site: www.neurosurgery.one (Cloudflare Pages, projeto `neurosurgery-one`, publica sozinho a cada push em `main`, pasta `site/`).

## Passos

1. Data de hoje (fuso America/Sao_Paulo) = `HOJE`, no formato AAAA-MM-DD.
2. Procure no PubMed, entre as doenças abaixo que não estão em pausa, **o melhor estudo do dia** que **ainda não esteja** em `gerador/dados/referencias.json`. Escolha **um só** (alterne as doenças ao longo dos dias, sem forçar: a relevância vem primeiro). Se nenhum for realmente relevante, pare aqui sem publicar.
   A qualidade vem antes da data (orientação do Dr. Montibeller, 30/11/2026): prefira meta-análises, ensaios randomizados, grandes séries e diretrizes.
   Comece pelos últimos 60 dias; se não houver nada bom, use a literatura anterior, inclusive trabalhos clássicos e de referência, mesmo que mais antigos.
   Evite relatos de caso, estudos pequenos de um só centro e estudos só de laboratório ou em animais.
   Em estudos mais antigos, diga no texto o ano da publicação (por exemplo, "um estudo publicado em 2019") e não os apresente como novidade.
   Arquivos por doença:
   - schwannoma vestibular → arquivo `schwannoma`
   - meningiomas → `meningiomas`
   - neuralgia do trigêmeo → `neuralgia`
   - espasmo hemifacial → `espasmo`
   - hidrocefalia / ETV / derivação → `hidrocefalia` (**em pausa desde 22/12/2026: não escolher**)
   Artigos retirados pelo Dr. (não publicar de novo; a referência continua em `referencias.json` para o estudo não ser escolhido):
   derivação lomboperitoneal na HPN, SINPHONI-2 (retirado em 22/12/2026);
   hidrocefalia comunicante, meta-análise em rede de Zhao et al. (retirado em 22/12/2026).
   Não escolha estudos cujo tema ou achado principal seja a derivação lomboperitoneal (lumboperitoneal shunt, LPS):
   o Dr. retirou os dois artigos sobre essa cirurgia.
3. Leia o resumo (abstract) do estudo e escreva um artigo para pacientes, em linguagem simples, sem exagerar os resultados. Use só números que estão no resumo.
   Tom: meio-termo entre o leigo e o técnico (orientação do Dr. Montibeller, 03/12/2026). Linguagem totalmente leiga
   enfraquece o texto; jargão sem explicação afasta o paciente. Use o nome médico correto de acessos, estruturas e
   complicações (por exemplo "craniotomia retrossigmoide", "trombose de seio venoso", "estenose", "hipertensão intracraniana",
   "tratamento endovascular") e explique-o em poucas palavras na primeira vez que aparecer.
   Não troque o termo técnico por perífrases vagas como "cirurgia por trás da orelha" ou "grandes veias do cérebro",
   mas também não empilhe termos técnicos sem explicação.
   O título deve dizer o achado principal com a terminologia correta, como faria um neurocirurgião falando com um paciente bem informado.
   Seja fiel ao escopo do estudo (por exemplo, se a revisão inclui todas as cirurgias da fossa posterior, não diga que é só sobre schwannoma).
   Tom para o paciente (orientação do Dr. Montibeller, 10/12/2026; regras completas em `PADRAO_COMENTARIOS.md`):
   comece pelo benefício ou pela resposta do estudo; risco e complicação com o tamanho real, no corpo, e não no título,
   no resumo ou nos "Principais pontos", a não ser que sejam o assunto do estudo; o texto nunca termina com limitação do estudo;
   não use "incerto", "incerteza", "não sabemos", "colado" nem travessão (traço longo); explique termos pouco conhecidos
   como a paciente os conhece (por exemplo "injeção anticoncepcional trimestral (acetato de medroxiprogesterona)").
   Termo científico (orientação do Dr., 22/12/2026): escreva "estudo randomizado", "ensaio clínico randomizado", "pacientes randomizados",
   nunca "com sorteio", "por sorteio" ou "sorteados" (ES "aleatorizado", EN "randomized", DE "randomisiert"). O build para se aparecer.
   Regra do Dr. (2026-12-11): **destaques (`numeros`) e títulos nunca trazem termos negativos** (complicação, recidiva,
   piora, falha, perda, morte, risco, alerta). Destaque só resultado favorável ou dado neutro (estudos, pacientes, controle,
   melhora). Riscos ficam no corpo do texto, em uma frase leve. Nunca cite mortes nem infartos; não use "grave(s)";
   efeito passageiro é descrito como "passageiro".
4. Português: acrescente um `dict(...)` ao final da lista `A` em `gerador/artigos/pt_<arquivo>.py` com
   `id` (slug sem acento, único), `data=HOJE`, `tag`, `doi`, `titulo`, `resumo`, `pontos` (3 itens),
   `numeros` (2 ou 3 pares valor/legenda), `secoes` (1 a 3 pares com títulos que nascem do assunto do artigo, como
   "Por que esse tumor afeta a visão?"; não repita títulos genéricos em série; a última seção pode continuar sendo
   "O que isso significa para você?", que é substituída pelo comentário do Dr. quando ele for aprovado).
   A lista é ordenada por data no build, então a posição não importa.
5. Traduções com o **mesmo `id`** (sem `data` e sem `doi`): acrescente ao final da lista `A` em
   `gerador/artigos/en_<arquivo>.py`, `es_<arquivo>.py` e `de_<arquivo>.py`.
   Siga o estilo dos artigos já existentes em cada idioma (títulos das seções, uso de vírgula decimal em ES/DE).
5b. Comentário do Dr.: em `gerador/comentarios/pt.py`, acrescente um rascunho com o mesmo `id`,
   `status="proposto"`, `texto` (45 a 100 palavras, primeira pessoa) e `perguntas` (1 a 3), seguindo `PADRAO_COMENTARIOS.md`.
   Nunca marque `status="aprovado"`: só o Dr. aprova. O rascunho não aparece no site. Traduções do comentário só depois da aprovação.
6. Acrescente a referência em `gerador/dados/referencias.json`: chave = DOI, com `autor` ("Sobrenome et al."), `titulo`, `revista` (abreviada), `ano`, `pmid`.
7. Rode `python3 gerador/build.py`. Confira que cada idioma mostra no máximo 1 artigo a mais que ontem e que não aparece aviso de arquivo faltando.
8. Commit em `main` com a mensagem `Artigo de HOJE` e push. O Cloudflare publica em cerca de 1 minuto.

## Regras

- Nunca invente estudo, número ou DOI. Se não houver estudo relevante hoje, não publique nada (no máximo 1 artigo por dia).
- Não dê conselho médico individual. O aviso fixo no fim de cada artigo já orienta a conversar com o médico; o texto termina com uma mensagem positiva de tratamento, e não com "Converse com sua equipe médica".
- O nome do autor aparece no cabeçalho, no rodapé e no título do quadro "Comentário do Dr. Guilherme Ramina Montibeller" (já estão no modelo); não o escreva no texto dos artigos.
- Os artigos em EN, ES e DE já mostram, no modelo, um quadro com link para a segunda opinião do gmontibeller.com no mesmo idioma; não o repita no texto.
- Publique só conteúdo pronto: nada de "em breve", espaço reservado ou item anunciado que ainda não existe.
- Nunca invente experiência, caso ou número no comentário do Dr.; casos próprios só os que ele fornecer.
