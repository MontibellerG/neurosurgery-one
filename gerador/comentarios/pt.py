# Comentários assinados do Dr. Guilherme Ramina Montibeller, por id de artigo.
# Regras: PADRAO_COMENTARIOS.md (na raiz do repositório).
# status="proposto": rascunho para revisão, NÃO aparece no site.
# status="aprovado": revisado pelo Dr.; aparece no artigo no lugar da seção "O que isso significa para você?".
# Só o Dr. muda o status para "aprovado" (ou pede que seja mudado).
# origem="meningiomas.com.br": comentário já publicado lá, reaproveitado aqui.
C = {

'meningioma-incidental-historia-natural': dict(
 status='aprovado', 
 texto='Cerca de metade dos meningiomas descobertos por acaso não cresce ou cresce cada vez mais devagar, e este estudo dá base sólida para acompanhar com tranquilidade. Comparo as ressonâncias medindo o volume do tumor ao longo do tempo, porque é a velocidade de crescimento que indica a hora de agir. Quando ela aparece, tratamos antes dos sintomas, com cirurgia ou radiocirurgia, e as chances de controle do tumor são excelentes.', 
 perguntas=['Quanto o volume do meu tumor mudou entre as últimas ressonâncias?', 'Com que intervalo devo repetir a ressonância no meu caso?']),

'sexo-e-recidiva-grau-2': dict(
 status='aprovado', 
 texto='Os primeiros anos depois da cirurgia de um meningioma grau 2 são os que pedem mais atenção, e este estudo mostra que isso vale principalmente para os homens. Nesse período, planejamos ressonâncias mais próximas e discutimos a radioterapia complementar com a radio-oncologia em cada caso. Com esse acompanhamento, uma eventual volta é encontrada cedo, ainda pequena, quando há boas opções de tratamento.', 
 perguntas=['Com que intervalo devo fazer ressonância nos próximos anos?', 'A radioterapia complementar está indicada no meu caso?']),

'anticoncepcional-injetavel-medroxiprogesterona': dict(
 status='aprovado', 
 origem='meningiomas.com.br', 
 texto='A injeção anticoncepcional trimestral (acetato de medroxiprogesterona) é um dos hormônios mais associados ao meningioma, e por isso sempre pergunto sobre o seu uso. A boa notícia é que esse é um fator que pode ser modificado: quando a paciente tem um meningioma, a troca por outro método, feita junto com o ginecologista, pode frear o crescimento do tumor e, em alguns casos, até reduzi-lo.', 
 perguntas=['O anticoncepcional que eu uso pode influenciar o meu meningioma?', 'Tendo um meningioma, qual método é mais adequado para mim?']),

'qualidade-de-vida-apos-cirurgia': dict(
 status='aprovado', 
 origem='meningiomas.com.br', 
 texto='Este estudo traz uma mensagem positiva: três meses depois da cirurgia de meningioma, os pacientes tinham retomado as atividades do dia a dia, a vida social melhorou e os testes de memória e raciocínio não pioraram. A recuperação é progressiva, e combinamos com cada paciente a volta ao trabalho, à direção e aos exercícios de acordo com a sua evolução.', 
 perguntas=['Quando posso voltar a trabalhar, dirigir e fazer exercícios?']),

'curva-de-aprendizado-nervo-facial': dict(
 status='aprovado', 
 texto='A função do rosto depois da cirurgia do schwannoma vestibular depende muito da experiência de quem opera, e os 11 estudos que avaliaram o nervo facial concordam nisso. Por isso esses tumores devem ser tratados em centros com experiência e com monitorização contínua do nervo facial durante toda a cirurgia. Nessas condições, a grande maioria dos pacientes com tumores pequenos e médios mantém o rosto normal ou quase normal.', 
 perguntas=['Qual acesso cirúrgico é o mais indicado para o meu tumor?', 'O meu tumor pode ser acompanhado ou tratado com radiocirurgia?']),

'audicao-apos-radiacao-longo-prazo': dict(
 status='aprovado', 
 texto='Mais da metade dos pacientes mantinha audição útil cerca de quatro anos depois da radiocirurgia, um tratamento que controla o crescimento do schwannoma na grande maioria dos casos. Quando a audição é prioridade, pesamos com o paciente o tamanho do tumor e a audição atual para escolher entre observação, radiocirurgia e microcirurgia, e seguimos com audiometrias periódicas. Se a audição diminuir, aparelhos auditivos e, em casos selecionados, o implante coclear ajudam a manter a comunicação.', 
 perguntas=['Qual opção preserva melhor a minha audição atual?', 'Com que frequência devo fazer audiometria?']),

'idiopatica-descompressao-ou-radiocirurgia': dict(
 status='aprovado', 
 texto='Mesmo sem uma compressão evidente na ressonância, a descompressão microvascular aliviou a dor com mais frequência do que a radiocirurgia nesta comparação de 600 pacientes. Avaliamos a ressonância com sequências finas, a saúde geral e a preferência de cada paciente para indicar o melhor caminho. Para quem prefere evitar a cirurgia aberta, a radiocirurgia continua uma boa alternativa, sem corte. Os dois tratamentos devolvem a muitos pacientes uma vida sem dor.', 
 perguntas=['A minha ressonância mostra algum vaso junto ao nervo trigêmeo?', 'Qual tratamento combina melhor com a minha saúde e a minha idade?']),

'descompressao-longo-prazo-1185-pacientes': dict(
 status='aprovado', 
 texto='Dez anos depois da descompressão microvascular, sete em cada dez pacientes estavam sem dor e sem remédio, e este estudo é a base do que oferecemos hoje na neuralgia do trigêmeo. Desde então a cirurgia ficou ainda mais segura, com ressonâncias mais detalhadas, microscópios e endoscópios modernos e monitorização durante a operação. Para quem não responde mais aos remédios, é o tratamento que age na causa e oferece a melhor chance de alívio duradouro.', 
 perguntas=['Sou candidato à descompressão microvascular?', 'Se eu não puder operar, qual é a melhor alternativa para mim?']),

'descompressao-resultado-10-anos-703-pacientes': dict(
 status='aprovado', 
 texto='Oitenta e quatro por cento dos operados tinham resultado excelente dez anos depois, o que mostra que a descompressão microvascular pode resolver o espasmo hemifacial de forma duradoura. Para proteger a audição e a força do rosto, operamos com monitorização neurofisiológica contínua, e o acompanhamento nos dois primeiros anos confirma o resultado. Para quem convive há anos com aplicações de toxina botulínica, é a chance de tratar a causa e ficar livre do espasmo.', 
 perguntas=['A ressonância mostra qual vaso comprime o meu nervo facial?', 'Quais são as minhas chances de não precisar mais da toxina?']),

'monitorizacao-intraoperatoria': dict(
 status='aprovado', 
 texto='A monitorização da audição durante a descompressão microvascular avisa o cirurgião a tempo de corrigir uma manobra, e este estudo confirma que ela funciona. Por isso usamos de rotina os potenciais evocados auditivos e a resposta lateral do nervo facial, acompanhados em tempo real por um neurofisiologista. Com essa proteção, a perda auditiva é pouco comum, e cerca de 95% dos pacientes ficam livres do espasmo a longo prazo.', 
 perguntas=['A minha cirurgia terá monitorização neurofisiológica?', 'Preciso fazer uma audiometria antes da cirurgia?']),

'escore-de-sucesso-da-endoscopia-criancas': dict(
 status='aprovado', 
 texto='Três informações simples, a idade da criança, a causa da hidrocefalia e se ela já teve válvula, estimam bem a chance de a terceiroventriculostomia endoscópica funcionar. Usamos esse escore para conversar com a família com números claros e escolher entre a endoscopia e a válvula. Quando a chance é boa, a criança pode crescer sem válvula; quando a válvula é a melhor escolha, ela também controla muito bem a hidrocefalia.', 
 perguntas=['Qual é o escore do meu filho e o que ele indica?', 'Se a endoscopia não funcionar, como vamos perceber e qual será o próximo passo?']),

'hpn-complexa-derivacao': dict(
 status='aprovado', 
 texto='Ter Alzheimer, parkinsonismo ou doença vascular junto com a hidrocefalia de pressão normal não impede que a derivação ajude, e a melhora do controle da urina foi parecida com a da forma pura. Nesses pacientes, fazemos o teste da punção lombar de alívio e avaliamos a marcha antes e depois, para indicar a válvula a quem tem chance real de benefício. Quando o teste é favorável, a válvula pode trazer mais segurança ao caminhar e mais autonomia.', 
 perguntas=['O teste da punção lombar está indicado no meu caso?', 'Quais dos meus sintomas têm mais chance de melhorar com a válvula?']),

'radioterapia-meningioma-atipico-roam': dict(
 status='aprovado', 
 origem='meningiomas.com.br', 
 texto='Este é o primeiro ensaio randomizado sobre o tema e responde a uma pergunta antiga: no meningioma grau 2 totalmente retirado, a radioterapia logo depois da cirurgia reduz a chance de o tumor voltar. É uma informação que fortalece o tratamento desses pacientes. A indicação continua individual, considerando localização, idade e saúde de cada pessoa, e é decidida junto com a radioterapia.', 
 perguntas=['Meu tumor foi grau 2 e foi retirado por completo?', 'Quais são os benefícios e os efeitos esperados da radioterapia no meu caso?']),

'progestagenos-meningioma-esfeno-orbitario': dict(
 status='aprovado', 
 origem='meningiomas.com.br', 
 texto='O meningioma esfeno-orbitário é um dos mais sensíveis a hormônios, e por isso sempre pergunto sobre o uso atual e passado de progestagênios, principalmente em dose alta, como o acetato de ciproterona. Esse conhecimento mudou o tratamento: suspender o hormônio, quando possível e junto com o ginecologista, pode frear o crescimento e às vezes reduzir o tumor. Quando a cirurgia é indicada, ela alivia a compressão sobre o olho e o nervo óptico.', 
 perguntas=['Os hormônios que uso ou usei podem ter relação com o meu meningioma?', 'Se eu suspender o hormônio, quando repetimos a ressonância?']),

'inteligencia-artificial-invasao-ossea': dict(
 status='aprovado', 
 origem='meningiomas.com.br', 
 texto='Saber antes da cirurgia se o meningioma invadiu o osso ajuda a planejar exatamente quanto osso retirar e como reconstruir o crânio. Hoje fazemos essa avaliação com ressonância e tomografia, confirmada durante a operação. A inteligência artificial deve tornar esse planejamento ainda mais preciso, ajudando a poupar osso saudável sempre que possível.', 
 perguntas=['Vou precisar de tomografia além da ressonância?', 'Se for preciso retirar osso, como será a reconstrução?']),

'radioterapia-pela-segunda-vez': dict(
 status='aprovado', 
 origem='meningiomas.com.br', 
 texto='Quando um meningioma volta depois da radioterapia, ainda existem caminhos de tratamento. Esta revisão mostra que um segundo curso de radiação controlou cerca de metade dos tumores, e ele pode ser combinado com uma nova cirurgia. A escolha leva em conta o grau do tumor, a localização e o tempo desde a primeira radioterapia, e é feita junto com a radioterapia para equilibrar o controle do tumor e a proteção do cérebro.', 
 perguntas=['No meu caso, é melhor operar de novo, irradiar de novo ou combinar os dois?', 'Como será o acompanhamento depois do novo tratamento?']),

'hospitais-com-mais-experiencia': dict(
 status='proposto', 
 texto='Operar um schwannoma vestibular exige uma equipe que faça essa cirurgia com regularidade, e este estudo nacional mostra o resultado disso: menos complicações, rosto mais preservado e alta mais cedo. Por isso trabalhamos com monitorização do nervo facial durante toda a cirurgia e com uma equipe acostumada a cuidar desses pacientes depois dela. Com esse cuidado, a maioria volta às suas atividades de forma progressiva e segura.', 
 perguntas=['No meu caso, é melhor observar, fazer radiocirurgia ou operar?', 'Como o nervo facial será protegido durante a cirurgia?']),

'celular-nao-aumenta-risco': dict(
 status='proposto', 
 texto='Muitos pacientes me perguntam se o celular causou o meningioma, e este estudo com quase meio milhão de pessoas responde com tranquilidade: não houve aumento de risco. O que realmente investigamos são fatores conhecidos, como radiação prévia na cabeça e uso de hormônios, porque alguns deles podem ser ajustados. Saber disso tira um peso desnecessário e deixa a atenção onde importa: acompanhar o tumor e tratá-lo no momento certo, com ótimas chances de controle.', 
 perguntas=['Há algum fator no meu histórico que tenha relação com o meningioma?', 'Algum remédio que uso deve ser revisto?']),

'opcoes-minimamente-invasivas-idosos': dict(
 status='proposto', 
 texto='A idade, sozinha, não tira de ninguém a chance de se livrar da dor da neuralgia do trigêmeo. Para quem tem 70 anos ou mais, escolhemos o tratamento pelo que pesa mais naquele momento: se a dor está insuportável, um procedimento percutâneo traz alívio rápido; se é possível esperar algumas semanas, a radiocirurgia oferece um controle mais duradouro. E, quando a saúde permite, a descompressão microvascular continua sendo uma ótima opção também nessa idade.', 
 perguntas=['Minha saúde permite a descompressão microvascular?', 'Preciso de alívio imediato ou posso esperar o efeito da radiocirurgia?']),

'descompressao-86-estudos-momento-da-cirurgia': dict(
 status='proposto', 
 texto='Esta meta-análise com 86 estudos mostra o que a descompressão microvascular oferece: melhora em 96% dos pacientes e recidiva rara. Ela também sugere que adiar a cirurgia por muitos anos pode reduzir um pouco o benefício. Por isso, quando a toxina botulínica deixa de dar o controle desejado, vale discutir a cirurgia sem demora. Durante a operação, procuramos todos os vasos que tocam o nervo facial, com microscópio e, quando útil, endoscópio, para tratar a causa de uma vez.', 
 perguntas=['A toxina ainda controla bem o meu espasmo, ou é hora de pensar na cirurgia?', 'A ressonância mostra qual vaso está comprimindo o nervo?']),

'valvula-por-videolaparoscopia-criancas': dict(
 status='proposto', 
 texto='A parte abdominal da válvula também importa para que ela funcione por muitos anos, e esta meta-análise com mais de 9 mil crianças mostra menos revisões e menos complicações quando o cateter é posicionado por videolaparoscopia. Quando indicado, fazemos essa etapa junto com a cirurgia pediátrica, vendo exatamente onde o cateter fica. É um detalhe técnico que ajuda a criança a viver com a válvula de forma tranquila, crescendo e brincando como as outras.', 
 perguntas=['A videolaparoscopia é indicada para o meu filho?', 'Quais sinais indicam que a válvula precisa ser revista?']),

}
