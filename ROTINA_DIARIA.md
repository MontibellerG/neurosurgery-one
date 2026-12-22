# Rotina de artigos: terças e quintas, no máximo 2 por semana, só com o comentário aprovado do Dr.

**Só com o comentário do Dr. (Dr. Montibeller, 22/12/2026):** "Publicações somente com comentários meus." Um artigo novo só vai ao ar
junto com o comentário assinado, depois que o Dr. aprovar esse comentário. A rotina **prepara** o artigo e o rascunho do comentário,
mostra o comentário ao Dr. e **não publica nada** até ele aprovar. Silêncio não é aprovação. O build deixa fora do site todo artigo
sem comentário aprovado.

**Um de cada vez:** se já houver um artigo esperando a aprovação do Dr., a rotina só lembra o Dr. desse artigo e não prepara outro.

**Frequência (Dr. Montibeller, 22/12/2026):** a rotina roda às **terças e quintas** e prepara **1 artigo por vez, no máximo 2 por semana somando todas as doenças** (substitui o limite de 1 por dia de 13/12/2026), e só quando houver um estudo realmente relevante (meta-análise, ensaio randomizado, grande série, diretriz ou trabalho clássico). Se hoje não houver estudo assim, **não prepare nada** e encerre a rotina sem commit. Vale mais um artigo forte por semana do que cinco fracos por dia. O objetivo é recuperar as exibições no Google. Reavaliação em março de 2027, junto com os artigos do gmontibeller.com.

**Pausa em hidrocefalia (Dr. Montibeller, 22/12/2026):** não publique artigos novos sobre hidrocefalia, ETV ou derivação
até o Dr. pedir para retomar. Escolha só entre as outras quatro doenças. As páginas de hidrocefalia que já estão no site continuam como estão.

**Estas regras valem mais que o texto da tarefa agendada**, se os dois discordarem.

Site: www.neurosurgery.one (Cloudflare Pages, projeto `neurosurgery-one`, publica sozinho a cada push em `main`, pasta `site/`).

## Passos

0. **Há artigo esperando aprovação?** Procure no GitHub os pull requests abertos com título que começa por `Aguardando aprovação:`.
   Se houver, confira se o Dr. já respondeu. Sem aprovação, mostre de novo a ele o comentário completo em português (como no passo 9)
   e pare aqui: não prepare outro artigo.
1. Data de hoje (fuso America/Sao_Paulo) = `HOJE`, no formato AAAA-MM-DD.
2. Procure no PubMed, entre as doenças abaixo que não estão em pausa, **o melhor estudo do dia** que **ainda não esteja** em `gerador/dados/referencias.json`. Escolha **um só** (alterne as doenças ao longo das semanas, sem forçar: a relevância vem primeiro). Se nenhum for realmente relevante, pare aqui, sem preparar nada.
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
   Nunca marque `status="aprovado"` sem a aprovação escrita do Dr. O rascunho não aparece no site. Traduções do comentário só depois da aprovação.
6. Acrescente a referência em `gerador/dados/referencias.json`: chave = DOI, com `autor` ("Sobrenome et al."), `titulo`, `revista` (abreviada), `ano`, `pmid`.
7. Rode `python3 gerador/build.py`. O número de artigos publicados deve ficar **igual** ao de antes, o artigo novo deve aparecer na linha
   "Fora do site, aguardando o comentário aprovado do Dr." e não pode haver aviso de arquivo faltando.
8. **Não envie nada para `main`.** Faça commit num ramo próprio e abra um pull request com o título `Aguardando aprovação: <título do artigo>`.
9. Mostre ao Dr., em português e em palavras simples (sem termos do GitHub): o título do artigo, o achado do estudo em uma ou duas frases
   com o link do estudo, e o **comentário completo com as perguntas**. Destaque as frases sobre a prática dele que ainda precisam de
   confirmação. Pergunte se pode publicar assim ou o que ele quer mudar.

## Depois que o Dr. aprovar o comentário

1. Aplique as correções dele. Se ele mudou o texto, a versão que vai ao ar é a dele; se você precisou reescrever algo, mostre de novo.
2. Marque `status="aprovado"` em `gerador/comentarios/pt.py` e acrescente as traduções em `en.py`, `es.py` e `de.py`, com o mesmo `id`.
3. Troque a `data` do artigo pelo dia da publicação. Nunca publique dois artigos no mesmo dia nem mais de 2 na mesma semana (segunda a domingo); se for o caso, espere e diga ao Dr. o dia.
4. Rode o build: cada idioma deve mostrar exatamente 1 artigo a mais. Tire "Aguardando aprovação:" do título do pull request e publique
   (merge em `main`). O Cloudflare atualiza o site em cerca de 1 minuto. Avise o Dr. com o link do artigo.
5. Se o Dr. recusar o artigo, feche o pull request e registre o estudo na lista de retirados do passo 2, para ele não ser escolhido de novo.

## Regras

- Nunca invente estudo, número ou DOI. Se não houver estudo relevante hoje, não prepare nada.
- Não dê conselho médico individual. O aviso fixo no fim de cada artigo já orienta a conversar com o médico; o texto termina com uma mensagem positiva de tratamento, e não com "Converse com sua equipe médica".
- O nome do autor aparece no cabeçalho, no rodapé e no título do quadro "Comentário do Dr. Guilherme Ramina Montibeller" (já estão no modelo); não o escreva no texto dos artigos.
- Os artigos em EN, ES e DE já mostram, no modelo, um quadro com link para a segunda opinião do gmontibeller.com no mesmo idioma; não o repita no texto.
- Publique só conteúdo pronto: nada de "em breve", espaço reservado ou item anunciado que ainda não existe.
- Nunca invente experiência, caso ou número no comentário do Dr.; casos próprios só os que ele fornecer.
