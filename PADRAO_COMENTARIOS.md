# Padrão dos comentários assinados do Dr. Guilherme Ramina Montibeller

Definido pelo Dr. Guilherme Ramina Montibeller em 10/12/2026, o mesmo padrão usado em meningiomas.com.br.
Vale para todo texto em que o Dr. fala em primeira pessoa no site, em todas as línguas.

## Formato neste site

- Todo artigo de "Novidades da pesquisa" só vai ao ar com um quadro **"Comentário do Dr. Guilherme Ramina Montibeller"**.
- Texto livre em 1 ou 2 parágrafos, de **45 a 100 palavras**, sem subtítulos fixos.
- **Perguntas opcionais, de 1 a 3**, que o paciente leva à avaliação.
- O quadro fica no fim do artigo, no lugar da seção genérica "O que isso significa para você?", que deixa de aparecer quando o comentário está aprovado.
- Os comentários ficam em `gerador/comentarios/pt.py` (traduções em `en.py`, `es.py`, `de.py`, com o mesmo id do artigo).
- `status="proposto"`: rascunho para revisão; nem ele nem o artigo aparecem no site. `status="aprovado"`: revisado pelo Dr., vai ao ar.
- A tradução só aparece quando o português está aprovado. Cada língua é escrita na própria língua, não traduzida palavra por palavra.

## Regras

1. **Primeira pessoa**, voz de quem trata a doença: o que avaliamos, que exame pedimos, como planejamos, com quem decidimos.
2. **Começo diferente em cada texto**, com o ponto principal daquele estudo. Nunca começar com "Na consulta" ou outra fórmula repetida; evitar repetir a palavra "consulta".
3. **Tom equilibrado e otimista.** Risco só quando o estudo trata dele, numa frase, seguida do que fazemos para prevenir ou tratar e do lado favorável. Terminar com mensagem positiva e realista de tratamento (controle, recuperação, cura quando possível), sem prometer resultado.
4. **Nada que assuste sem necessidade.** Não descrever sofrimento da recuperação; falar em retomada progressiva. Não usar "incerto", "incerteza" ou "não sabemos" como bordão.
5. **As limitações do estudo ficam no corpo do artigo.** No comentário, só se mudarem a leitura do resultado, em linguagem natural.
6. **Não antecipar decisões que dependem da avaliação individual** nem detalhar estratégias cirúrgicas do caso; dizer que existem estratégias seguras e que o plano é definido na avaliação.
7. **Autoridade, não vagueza.** Dizer o que é feito (análise molecular, equipe multidisciplinar, radiocirurgia, tratamento endovascular etc.), nunca "quando surgir o problema, vamos procurar".
8. **Termos claros.** "Junto ao" e não "colado"; explicar na primeira menção termos pouco conhecidos, por exemplo "injeção anticoncepcional trimestral (acetato de medroxiprogesterona)". Usar "estudo randomizado" ou "ensaio clínico randomizado", nunca "com sorteio" (22/12/2026).
9. **Só fatos verdadeiros.** Nunca inventar experiências, casos ou números. Casos próprios só os que o Dr. fornecer. Frases sobre a rotina do Dr. ("usamos monitorização", "medimos o volume") são confirmadas por ele na revisão.
10. **Perguntas úteis**, que levem a uma decisão do caso do paciente; evitar perguntas que ele não consegue usar (por exemplo, "Há algum estudo clínico aberto para o meu caso?").
11. **Sem travessão** (o traço longo) em nenhuma língua. O nome sempre completo: Dr. Guilherme Ramina Montibeller.
12. **Nada é publicado sem a revisão do Dr.**

## Por que

O Google valoriza, em temas de saúde, análise original e experiência própria, e desvaloriza páginas que apenas resumem outras fontes sem acrescentar valor ou que são produzidas em escala com pouco valor
([conteúdo útil](https://developers.google.com/search/docs/fundamentals/creating-helpful-content),
[políticas de spam](https://developers.google.com/search/docs/essentials/spam-policies)).
Começos idênticos e blocos de limitações repetidos em dezenas de páginas parecem texto de modelo, e não a opinião de um especialista.

## Exemplo

> A grande maioria dos pacientes não tem crises na primeira semana depois da cirurgia de meningioma, e este estudo confirma isso. Quando o risco é maior, pelo edema ou pela localização do tumor, usamos medicação preventiva e combinamos com a família, antes da alta, como agir. Esse preparo simples deixa a recuperação mais tranquila e segura.

## Corpo do artigo (o texto não assinado)

As mesmas regras de tom valem para o corpo: começar pelo benefício ou pela resposta, risco com o tamanho real e fora do título, do resumo e dos "Principais pontos" (a não ser que seja o assunto do estudo), sem "incerto" e sem "colado", e títulos de seção que nascem do assunto em vez de títulos genéricos repetidos.

## O que o build confere sozinho

`python3 gerador/build.py` para com erro se um comentário (proposto ou aprovado) tiver menos de 45 ou mais de 100 palavras, mais de 2 parágrafos, mais de 3 perguntas, "incert", "não sabemos", "colad" (e equivalentes em EN/ES/DE), travessão, começo "Na consulta" ou o mesmo começo de outro comentário. Também para se aparecer travessão em qualquer página do site.
O resto (tom, fatos, utilidade das perguntas) depende da revisão do Dr.
