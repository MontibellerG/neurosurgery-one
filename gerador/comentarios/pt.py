# Comentários assinados do Dr. Guilherme Ramina Montibeller, por id de artigo.
# Regras: PADRAO_COMENTARIOS.md (na raiz do repositório).
# status="proposto": rascunho para revisão, NÃO aparece no site.
# status="aprovado": revisado pelo Dr.; aparece no artigo no lugar da seção "O que isso significa para você?".
# Só o Dr. muda o status para "aprovado" (ou pede que seja mudado).
C = {

# ---------------- meningiomas ----------------
"meningioma-incidental-historia-natural": dict(status="proposto",
 texto="Cerca de metade dos meningiomas descobertos por acaso não cresce ou cresce cada vez mais devagar, e este estudo dá base sólida para acompanhar com tranquilidade. Comparo as ressonâncias medindo o volume do tumor ao longo do tempo, porque é a velocidade de crescimento que indica a hora de agir. Quando ela aparece, tratamos antes dos sintomas, com cirurgia ou radiocirurgia, e as chances de controle do tumor são excelentes.",
 perguntas=["Quanto o volume do meu tumor mudou entre as últimas ressonâncias?",
            "Com que intervalo devo repetir a ressonância no meu caso?"]),

"sexo-e-recidiva-grau-2": dict(status="proposto",
 texto="Os primeiros anos depois da cirurgia de um meningioma grau 2 são os que pedem mais atenção, e este estudo mostra que isso vale principalmente para os homens. Nesse período, planejamos ressonâncias mais próximas e discutimos a radioterapia complementar com a radio-oncologia em cada caso. Com esse acompanhamento, uma eventual volta é encontrada cedo, ainda pequena, quando há boas opções de tratamento.",
 perguntas=["Com que intervalo devo fazer ressonância nos próximos anos?",
            "A radioterapia complementar está indicada no meu caso?"]),

"anticoncepcional-injetavel-medroxiprogesterona": dict(status="proposto",
 texto="A injeção anticoncepcional trimestral (acetato de medroxiprogesterona) se associou a mais meningiomas, e esse dado já orienta a escolha do método em quem tem o tumor. Quando encontro um meningioma em uma paciente que usa a injeção, combinamos com o ginecologista a troca por outro método. Nos meningiomas ligados a progestagênios, a suspensão do hormônio muitas vezes leva à estabilização e até à redução do tumor, o que em vários casos evita a cirurgia.",
 perguntas=["Qual método anticoncepcional é mais adequado para mim agora?",
            "Depois da troca, quando repetimos a ressonância?"]),

"qualidade-de-vida-apos-cirurgia": dict(status="proposto",
 texto="Memória, atenção e raciocínio ficaram estáveis depois da cirurgia do meningioma grau 1, e em três meses a vida social estava até melhor do que antes. É esse o caminho que planejo com cada paciente: retomada progressiva das atividades, com a volta ao trabalho e às caminhadas combinada com a família e, quando ajuda, com fisioterapia. Na grande maioria das vezes, o dia a dia volta ao normal nas semanas seguintes, agora sem o tumor.",
 perguntas=["Quando posso voltar a dirigir e a trabalhar?",
            "A fisioterapia vai ajudar na minha recuperação?"]),

# ---------------- schwannoma vestibular ----------------
"curva-de-aprendizado-nervo-facial": dict(status="proposto",
 texto="A função do rosto depois da cirurgia do schwannoma vestibular depende muito da experiência de quem opera, e os 11 estudos que avaliaram o nervo facial concordam nisso. Por isso esses tumores devem ser tratados em centros com experiência e com monitorização contínua do nervo facial durante toda a cirurgia. Nessas condições, a grande maioria dos pacientes com tumores pequenos e médios mantém o rosto normal ou quase normal.",
 perguntas=["Qual acesso cirúrgico é o mais indicado para o meu tumor?",
            "O meu tumor pode ser acompanhado ou tratado com radiocirurgia?"]),

"audicao-apos-radiacao-longo-prazo": dict(status="proposto",
 texto="Mais da metade dos pacientes mantinha audição útil cerca de quatro anos depois da radiocirurgia, um tratamento que controla o crescimento do schwannoma na grande maioria dos casos. Quando a audição é prioridade, pesamos com o paciente o tamanho do tumor e a audição atual para escolher entre observação, radiocirurgia e microcirurgia, e seguimos com audiometrias periódicas. Se a audição diminuir, aparelhos auditivos e, em casos selecionados, o implante coclear ajudam a manter a comunicação.",
 perguntas=["Qual opção preserva melhor a minha audição atual?",
            "Com que frequência devo fazer audiometria?"]),

# ---------------- neuralgia do trigêmeo ----------------
"idiopatica-descompressao-ou-radiocirurgia": dict(status="proposto",
 texto="Mesmo sem uma compressão evidente na ressonância, a descompressão microvascular aliviou a dor com mais frequência do que a radiocirurgia nesta comparação de 600 pacientes. Avaliamos a ressonância com sequências finas, a saúde geral e a preferência de cada paciente para indicar o melhor caminho. Para quem prefere evitar a cirurgia aberta, a radiocirurgia continua uma boa alternativa, sem corte. Os dois tratamentos devolvem a muitos pacientes uma vida sem dor.",
 perguntas=["A minha ressonância mostra algum vaso junto ao nervo trigêmeo?",
            "Qual tratamento combina melhor com a minha saúde e a minha idade?"]),

"descompressao-longo-prazo-1185-pacientes": dict(status="proposto",
 texto="Dez anos depois da descompressão microvascular, sete em cada dez pacientes estavam sem dor e sem remédio, e este estudo é a base do que oferecemos hoje na neuralgia do trigêmeo. Desde então a cirurgia ficou ainda mais segura, com ressonâncias mais detalhadas, microscópios e endoscópios modernos e monitorização durante a operação. Para quem não responde mais aos remédios, é o tratamento que age na causa e oferece a melhor chance de alívio duradouro.",
 perguntas=["Sou candidato à descompressão microvascular?",
            "Se eu não puder operar, qual é a melhor alternativa para mim?"]),

# ---------------- espasmo hemifacial ----------------
"descompressao-resultado-10-anos-703-pacientes": dict(status="proposto",
 texto="Oitenta e quatro por cento dos operados tinham resultado excelente dez anos depois, o que mostra que a descompressão microvascular pode resolver o espasmo hemifacial de forma duradoura. Para proteger a audição e a força do rosto, operamos com monitorização neurofisiológica contínua, e o acompanhamento nos dois primeiros anos confirma o resultado. Para quem convive há anos com aplicações de toxina botulínica, é a chance de tratar a causa e ficar livre do espasmo.",
 perguntas=["A ressonância mostra qual vaso comprime o meu nervo facial?",
            "Quais são as minhas chances de não precisar mais da toxina?"]),

"monitorizacao-intraoperatoria": dict(status="proposto",
 texto="A monitorização da audição durante a descompressão microvascular avisa o cirurgião a tempo de corrigir uma manobra, e este estudo confirma que ela funciona. Por isso usamos de rotina os potenciais evocados auditivos e a resposta lateral do nervo facial, acompanhados em tempo real por um neurofisiologista. Com essa proteção, a perda auditiva é pouco comum, e cerca de 95% dos pacientes ficam livres do espasmo a longo prazo.",
 perguntas=["A minha cirurgia terá monitorização neurofisiológica?",
            "Preciso fazer uma audiometria antes da cirurgia?"]),

# ---------------- hidrocefalia ----------------
"escore-de-sucesso-da-endoscopia-criancas": dict(status="proposto",
 texto="Três informações simples, a idade da criança, a causa da hidrocefalia e se ela já teve válvula, estimam bem a chance de a terceiroventriculostomia endoscópica funcionar. Usamos esse escore para conversar com a família com números claros e escolher entre a endoscopia e a válvula. Quando a chance é boa, a criança pode crescer sem válvula; quando a válvula é a melhor escolha, ela também controla muito bem a hidrocefalia.",
 perguntas=["Qual é o escore do meu filho e o que ele indica?",
            "Se a endoscopia não funcionar, como vamos perceber e qual será o próximo passo?"]),

"hpn-complexa-derivacao": dict(status="proposto",
 texto="Ter Alzheimer, parkinsonismo ou doença vascular junto com a hidrocefalia de pressão normal não impede que a derivação ajude, e a melhora do controle da urina foi parecida com a da forma pura. Nesses pacientes, fazemos o teste da punção lombar de alívio e avaliamos a marcha antes e depois, para indicar a válvula a quem tem chance real de benefício. Quando o teste é favorável, a válvula pode trazer mais segurança ao caminhar e mais autonomia.",
 perguntas=["O teste da punção lombar está indicado no meu caso?",
            "Quais dos meus sintomas têm mais chance de melhorar com a válvula?"]),

}
