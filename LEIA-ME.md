# neurosurgery.one

Site estático (HTML + CSS, sem banco de dados). Para ver no computador, abra `site/index.html` no navegador.

## Estrutura

| Página | Arquivo |
|---|---|
| Entrada com a divisão pacientes / profissionais | `site/index.html` |
| Índice para pacientes e familiares | `site/pacientes.html` |
| Guias por doença (formato do meningiomas.com.br) | `site/pacientes/*.html` |
| Área para médicos, neurocirurgiões, profissionais e estudantes | `site/profissionais.html` |
| Vídeos | `site/videos.html` |

Os textos ficam em `gerador/conteudo_pacientes.py` e `gerador/conteudo_profissionais.py`.
Depois de editar, rode `python3 gerador/build.py` para regenerar todas as páginas com o mesmo cabeçalho e rodapé.
Também é possível editar os `.html` direto, mas a próxima regeneração sobrescreve essas edições.

## Imagens

- Logo: recortado do `Logo/3D mockupp.png` (cérebro azul) e a textura de couro preto do mesmo arquivo.
- Geradas no ChatGPT nesta sessão (originais em `imagens-chatgpt/`): hidrocefalia com terceiroventriculostomia, porta de pacientes e porta de profissionais.
- Já existentes na pasta WWW: `Images-GMN` (schwannoma, neuralgia, espasmo) e as ilustrações do meningiomas.com.br.
- Imagem cirúrgica própria: quadro e vídeo de `5-ALA/5-ALA-MENIN-SHORT-VIDEO.mp4` (reduzido para 1 MB).

## Vídeos: como publicar

1. **Clipes curtos (até ~20 s, < 10 MB):** coloque o `.mp4` em `site/video/` e use a tag `<video>` como no exemplo do 5-ALA.
2. **Vídeos longos (aulas, cirurgias completas):** publique no YouTube (pode ser "não listado") ou no Vimeo e acrescente o código de incorporação em `pagina_videos()` no `gerador/build.py`, só quando o vídeo já estiver publicado:
   `<iframe src="https://www.youtube-nocookie.com/embed/ID_DO_VIDEO" title="..." allowfullscreen loading="lazy"></iframe>`
   O YouTube exige "restrição de idade" em alguns vídeos cirúrgicos; o Vimeo não costuma ter esse problema e permite esconder o vídeo fora do site.

## Publicar no domínio www.neurosurgery.one

Qualquer hospedagem de site estático serve (Netlify, Cloudflare Pages, GitHub Pages ou a mesma hospedagem do meningiomas.com.br): suba o conteúdo da pasta `site/` e aponte o DNS do domínio para ela.

**Regra:** o site mostra só conteúdo pronto. Nada de "em breve", espaço reservado ou vídeo que ainda não existe. O `build.py` falha se encontrar esse tipo de texto.

**Comentários assinados do Dr.:** seguem o `PADRAO_COMENTARIOS.md`. Ficam em `gerador/comentarios/` e só aparecem no site com `status="aprovado"`, depois da revisão do Dr. Guilherme Ramina Montibeller.
