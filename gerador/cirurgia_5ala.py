# Página fixa "Cirurgia do meningioma com 5-ALA", nas quatro línguas, baseada nos três estudos do Dr. e da equipe do INC.
# Não é artigo de novidades: fica ligada ao guia de meningiomas, à página de profissionais e à de vídeos.
SLUG = "cirurgia-com-5-ala"
DATA = "2026-12-22"          # publicação
MODIFICADO = "2026-12-22"    # mude ao revisar o texto
# DOI de cada estudo, do mais recente ao mais antigo, e o endereço do resumo no gmontibeller.com em cada língua.
_G = "https://gmontibeller.com/"
# página para pacientes no site irmão, uma por língua
MENINGIOMAS = {
 "pt": "https://meningiomas.com.br/cirurgia-5-ala",
 "en": "https://meningiomas.com.br/en/cirurgia-5-ala",
 "es": "https://meningiomas.com.br/es/cirurgia-5-ala",
 "de": "https://meningiomas.com.br/de/cirurgia-5-ala",
}
ESTUDOS = [
 ("10.1227/neu.0000000000004209", dict(pt=_G+"publicacoes/5-ala-classificacao-binaria-simpson-meningioma/", en=_G+"en/publications/5-ala-binary-classification-simpson-meningioma/",
   es=_G+"es/publicaciones/5-ala-binary-classification-simpson-meningioma/", de=_G+"de/publikationen/5-ala-binary-classification-simpson-meningioma/")),
 ("10.3205/21dgnc457", dict(pt=_G+"publicacoes/5-ala-grau-de-ressecao-meningioma/", en=_G+"en/publications/5-ala-meningioma-resection-grading/",
   es=_G+"es/publicaciones/5-ala-meningioma-resection-grading/", de=_G+"de/publikationen/5-ala-meningioma-resection-grading/")),
 ("10.1055/s-0039-1679423", dict(pt=_G+"publicacoes/5-ala-cirurgia-meningioma-ressecao-total/", en=_G+"en/publications/5-ala-meningioma-surgery-total-resection/",
   es=_G+"es/publicaciones/5-ala-meningioma-surgery-total-resection/", de=_G+"de/publikationen/5-ala-meningioma-surgery-total-resection/")),
]
C = {
"pt": dict(
 titulo="Cirurgia do meningioma com 5-ALA: como a fluorescência ajuda a ver o tumor",
 desc="Como funciona a cirurgia de meningioma guiada por fluorescência com 5-ALA e o que mostrou a série de 265 meningiomas operados em Curitiba.",
 tag="Técnica cirúrgica",
 lead="O ácido 5-aminolevulínico (5-ALA) faz o meningioma brilhar em tom vermelho-rosado sob a luz azul do microscópio. No fim da cirurgia, essa luz ajuda a procurar pequenos restos de tumor que a luz branca não mostra.",
 pontos=["O 5-ALA é tomado por via oral antes da cirurgia, e quase todos os meningiomas ficam fluorescentes.",
         "Depois da retirada, o cirurgião volta a examinar o local, a dura-máter e o osso com a luz azul.",
         "A técnica complementa a escala de Simpson, usada desde 1957 para descrever quanto do tumor foi retirado."],
 numeros=[("265", "meningiomas operados com 5-ALA entre 2018 e 2025"), ("95,8%", "brilharam com o 5-ALA"), ("85,0%", "dos que brilharam terminaram com o leito do tumor livre")],
 fig="Meningioma sob a luz azul do microscópio: o tecido tumoral aparece em vermelho (cirurgia própria).",
 secoes=[
  ("Por que o meningioma brilha?", "O 5-ALA é uma substância que o próprio corpo produz em pequena quantidade. Ao receber uma dose maior, as células do tumor acumulam um derivado dela, a protoporfirina IX, que emite luz vermelha quando iluminada de azul. O recurso já é padrão na cirurgia dos gliomas malignos e vem sendo incorporado à cirurgia dos meningiomas."),
  ("O que muda durante a cirurgia?", "A maior parte da operação segue a microcirurgia habitual, com luz branca. A diferença aparece quando o tumor parece ter sido todo retirado: o microscópio passa para a luz azul, e o cirurgião examina o leito do tumor, a dura-máter (a membrana onde o meningioma se prende) e o retalho ósseo. O que ainda brilha pode ser retirado na mesma cirurgia, sempre respeitando os nervos, os vasos e o cérebro ao redor."),
  ("O que essa segunda inspeção encontra?", "No estudo apresentado em 2021, com 32 pacientes e 36 tumores, todos os meningiomas brilharam. Em 22% dos casos havia tecido fluorescente que não tinha sido notado com a luz branca. Ele pôde ser retirado por completo em todos esses casos, e o exame ao microscópio confirmou que continha células do tumor."),
  ("Como registrar o resultado?", "A escala de Simpson descreve o que o cirurgião vê com a luz branca. A série publicada em 2026 na revista Neurosurgery, com 265 meningiomas em 244 pacientes, propõe acrescentar duas perguntas simples: restou alguma massa fluorescente no leito do tumor? Restou brilho em tecido de aparência normal ao redor?\n\nO leito ficou livre em 85,0% dos tumores que brilharam. O brilho em tecido de aparência normal foi mais frequente, em 61,8%, sobretudo em tumores da convexidade, da foice e da fossa posterior. O estudo é retrospectivo e descreve o método; pesquisas prospectivas vão medir quanto ele contribui para o controle a longo prazo."),
  ("O que isso representa para quem vai operar?", "O 5-ALA dá ao cirurgião mais uma forma de conferir o resultado antes de encerrar a cirurgia. Somado ao planejamento, à microcirurgia e ao acompanhamento com ressonância, ele apoia o objetivo de uma retirada completa e segura, com boas perspectivas de controle duradouro do tumor.")],
 perg_h="Perguntas para levar à avaliação",
 perguntas=["A fluorescência com 5-ALA é indicada para o meu tumor?", "Que grau de retirada é possível na localização do meu meningioma?", "Como o resultado da cirurgia vai orientar o meu acompanhamento?"],
 est_h="Os estudos desta página", est_p="Trabalhos do {a}, que introduziu a cirurgia de meningioma com 5-ALA no Instituto de Neurologia de Curitiba (INC) em 2018, e da equipe do INC.",
 resumo_link="Resumo em gmontibeller.com", rev_link="Revisão de 9 estudos sobre o 5-ALA no meningioma", pro_link="Resumo técnico para profissionais", men_link="Guia para pacientes sobre o 5-ALA em meningiomas.com.br",
 saiba="Como funciona a cirurgia com 5-ALA", guia_frase='A <a href="{u}">fluorescência com 5-ALA</a> ajuda a ver o tumor durante a operação.'),
"en": dict(
 titulo="Meningioma surgery with 5-ALA: how fluorescence helps the surgeon see the tumor",
 desc="How 5-ALA fluorescence-guided meningioma surgery works, and what a series of 265 meningiomas operated on in Curitiba, Brazil, has shown.",
 tag="Surgical technique",
 lead="5-aminolevulinic acid (5-ALA) makes a meningioma glow pinkish-red under the microscope's blue light. At the end of surgery, that light helps the surgeon look for small tumor remnants that white light does not show.",
 pontos=["5-ALA is taken by mouth before surgery, and almost all meningiomas become fluorescent.",
         "Once the tumor is out, the surgeon examines the area, the dura mater and the bone again under blue light.",
         "The technique complements the Simpson grade, used since 1957 to describe how much of the tumor was removed."],
 numeros=[("265", "meningiomas operated on with 5-ALA from 2018 to 2025"), ("95.8%", "glowed with 5-ALA"), ("85.0%", "of those that glowed ended with a clear tumor bed")],
 fig="Meningioma under the microscope's blue light: tumor tissue appears red (own case).",
 secoes=[
  ("Why does a meningioma glow?", "5-ALA is a substance the body itself makes in small amounts. When a larger dose is given, tumor cells build up one of its products, protoporphyrin IX, which gives off red light when lit with blue. It is already standard in surgery for malignant gliomas and is now being brought into meningioma surgery."),
  ("What changes during the operation?", "Most of the operation is standard microsurgery under white light. The difference comes when the tumor appears to be fully removed: the microscope switches to blue light, and the surgeon examines the tumor bed, the dura mater (the membrane the meningioma is attached to) and the bone flap. Tissue that still glows can be removed in the same operation, always with care for the surrounding nerves, vessels and brain."),
  ("What does this second look find?", "In the study presented in 2021, with 32 patients and 36 tumors, every meningioma glowed. In 22% of cases there was fluorescent tissue that had not been noticed under white light. It could be completely removed in all of those cases, and laboratory analysis confirmed that it contained tumor cells."),
  ("How is the result recorded?", "The Simpson grade describes what the surgeon sees under white light. The series published in Neurosurgery in 2026, with 265 meningiomas in 244 patients, proposes adding two simple questions: is there any fluorescent mass left in the tumor bed? Is there any glow left in normal-looking tissue around it?\n\nThe tumor bed was clear in 85.0% of the tumors that glowed. A glow in normal-looking tissue was more common, at 61.8%, mainly in convexity, falx and posterior fossa tumors. The study is retrospective and describes the method; prospective research will measure how much it adds to long-term control."),
  ("What does this mean if you are having surgery?", "5-ALA gives the surgeon one more way to check the result before finishing the operation. Together with planning, microsurgery and MRI follow-up, it supports the goal of complete and safe removal, with good prospects of lasting tumor control.")],
 perg_h="Questions to bring to your assessment",
 perguntas=["Is 5-ALA fluorescence suitable for my tumor?", "What degree of removal is possible where my meningioma is?", "How will the result of surgery guide my follow-up?"],
 est_h="The studies behind this page", est_p="Work by {a}, who introduced 5-ALA meningioma surgery at the Instituto de Neurologia de Curitiba (INC), Brazil, in 2018, and the INC team.",
 resumo_link="Summary at gmontibeller.com", rev_link="Review of 9 studies on 5-ALA in meningioma", pro_link="Technical summary for professionals", men_link="Patient guide to 5-ALA at meningiomas.com.br",
 saiba="How surgery with 5-ALA works", guia_frase='<a href="{u}">5-ALA fluorescence</a> helps the surgeon see the tumor during the operation.'),
"es": dict(
 titulo="Cirugía del meningioma con 5-ALA: cómo la fluorescencia ayuda a ver el tumor",
 desc="Cómo funciona la cirugía del meningioma guiada por fluorescencia con 5-ALA y qué mostró la serie de 265 meningiomas operados en Curitiba, Brasil.",
 tag="Técnica quirúrgica",
 lead="El ácido 5-aminolevulínico (5-ALA) hace que el meningioma brille en un tono rojo rosado bajo la luz azul del microscopio. Al final de la cirugía, esa luz ayuda a buscar pequeños restos de tumor que la luz blanca no muestra.",
 pontos=["El 5-ALA se toma por vía oral antes de la cirugía, y casi todos los meningiomas se vuelven fluorescentes.",
         "Tras la extirpación, el cirujano vuelve a examinar la zona, la duramadre y el hueso con la luz azul.",
         "La técnica complementa la escala de Simpson, usada desde 1957 para describir cuánto tumor se ha extirpado."],
 numeros=[("265", "meningiomas operados con 5-ALA entre 2018 y 2025"), ("95,8%", "brillaron con el 5-ALA"), ("85,0%", "de los que brillaron terminaron con el lecho del tumor libre")],
 fig="Meningioma bajo la luz azul del microscopio: el tejido tumoral se ve en rojo (cirugía propia).",
 secoes=[
  ("¿Por qué brilla el meningioma?", "El 5-ALA es una sustancia que el propio cuerpo produce en pequeña cantidad. Al recibir una dosis mayor, las células del tumor acumulan un derivado, la protoporfirina IX, que emite luz roja cuando se ilumina con luz azul. El recurso ya es estándar en la cirugía de los gliomas malignos y se está incorporando a la de los meningiomas."),
  ("¿Qué cambia durante la cirugía?", "La mayor parte de la operación sigue la microcirugía habitual, con luz blanca. La diferencia llega cuando el tumor parece extirpado por completo: el microscopio pasa a la luz azul y el cirujano examina el lecho del tumor, la duramadre (la membrana donde se adhiere el meningioma) y el colgajo óseo. Lo que todavía brilla puede retirarse en la misma cirugía, siempre respetando los nervios, los vasos y el cerebro de alrededor."),
  ("¿Qué encuentra esta segunda inspección?", "En el estudio presentado en 2021, con 32 pacientes y 36 tumores, todos los meningiomas brillaron. En el 22% de los casos había tejido fluorescente que no se había visto con la luz blanca. Pudo retirarse por completo en todos esos casos, y el análisis de laboratorio confirmó que contenía células del tumor."),
  ("¿Cómo se registra el resultado?", "La escala de Simpson describe lo que el cirujano ve con la luz blanca. La serie publicada en 2026 en la revista Neurosurgery, con 265 meningiomas en 244 pacientes, propone añadir dos preguntas sencillas: ¿queda alguna masa fluorescente en el lecho del tumor? ¿Queda brillo en tejido de aspecto normal alrededor?\n\nEl lecho quedó libre en el 85,0% de los tumores que brillaron. El brillo en tejido de aspecto normal fue más frecuente, del 61,8%, sobre todo en tumores de la convexidad, de la hoz y de la fosa posterior. El estudio es retrospectivo y describe el método; las investigaciones prospectivas medirán cuánto aporta al control a largo plazo."),
  ("¿Qué supone para quien se va a operar?", "El 5-ALA da al cirujano una forma más de comprobar el resultado antes de terminar la cirugía. Junto con la planificación, la microcirugía y el seguimiento con resonancia, apoya el objetivo de una extirpación completa y segura, con buenas perspectivas de control duradero del tumor.")],
 perg_h="Preguntas para llevar a la evaluación",
 perguntas=["¿Está indicada la fluorescencia con 5-ALA para mi tumor?", "¿Qué grado de extirpación es posible en la localización de mi meningioma?", "¿Cómo orientará el resultado de la cirugía mi seguimiento?"],
 est_h="Los estudios de esta página", est_p="Trabajos del {a}, que introdujo la cirugía del meningioma con 5-ALA en el Instituto de Neurologia de Curitiba (INC), Brasil, en 2018, y del equipo del INC.",
 resumo_link="Resumen en gmontibeller.com", rev_link="Revisión de 9 estudios sobre el 5-ALA en el meningioma", pro_link="Resumen técnico para profesionales", men_link="Guía para pacientes sobre el 5-ALA en meningiomas.com.br",
 saiba="Cómo funciona la cirugía con 5-ALA", guia_frase='La <a href="{u}">fluorescencia con 5-ALA</a> ayuda a ver el tumor durante la operación.'),
"de": dict(
 titulo="Meningeom-Operation mit 5-ALA: Wie Fluoreszenz hilft, den Tumor zu sehen",
 desc="Wie die fluoreszenzgestützte Meningeom-Operation mit 5-ALA funktioniert und was eine Serie von 265 in Curitiba, Brasilien, operierten Meningeomen gezeigt hat.",
 tag="Operationstechnik",
 lead="5-Aminolävulinsäure (5-ALA) lässt das Meningeom im blauen Licht des Mikroskops rosarot leuchten. Am Ende der Operation hilft dieses Licht, kleine Tumorreste zu suchen, die im Weißlicht nicht zu sehen sind.",
 pontos=["5-ALA wird vor der Operation getrunken, und fast alle Meningeome fluoreszieren danach.",
         "Nach der Entfernung untersucht der Chirurg das Operationsgebiet, die Dura mater und den Knochen noch einmal im blauen Licht.",
         "Die Technik ergänzt die Simpson-Skala, die seit 1957 beschreibt, wie viel vom Tumor entfernt wurde."],
 numeros=[("265", "mit 5-ALA operierte Meningeome von 2018 bis 2025"), ("95,8 %", "leuchteten mit 5-ALA"), ("85,0 %", "der leuchtenden Tumoren: Tumorbett am Ende frei")],
 fig="Meningeom im blauen Licht des Mikroskops: Tumorgewebe erscheint rot (eigener Fall).",
 secoes=[
  ("Warum leuchtet das Meningeom?", "5-ALA ist eine Substanz, die der Körper in kleinen Mengen selbst bildet. Bei einer höheren Dosis reichern die Tumorzellen ein Folgeprodukt an, das Protoporphyrin IX, das bei blauer Beleuchtung rot leuchtet. In der Chirurgie maligner Gliome ist das Verfahren bereits Standard, und es hält nun auch Einzug in die Meningeom-Chirurgie."),
  ("Was ändert sich während der Operation?", "Der größte Teil der Operation ist die übliche Mikrochirurgie im Weißlicht. Der Unterschied zeigt sich, wenn der Tumor vollständig entfernt scheint: Das Mikroskop wird auf blaues Licht umgestellt, und der Chirurg untersucht das Tumorbett, die Dura mater (die Hirnhaut, an der das Meningeom haftet) und den Knochendeckel. Was noch leuchtet, kann in derselben Operation entfernt werden, stets unter Schonung der umgebenden Nerven, Gefäße und des Gehirns."),
  ("Was findet dieser zweite Blick?", "In der 2021 vorgestellten Studie mit 32 Patienten und 36 Tumoren leuchteten alle Meningeome. In 22 % der Fälle fand sich fluoreszierendes Gewebe, das im Weißlicht nicht aufgefallen war. Es ließ sich in allen diesen Fällen vollständig entfernen, und die feingewebliche Untersuchung bestätigte darin Tumorzellen."),
  ("Wie wird das Ergebnis festgehalten?", "Die Simpson-Skala beschreibt, was der Chirurg im Weißlicht sieht. Die 2026 in der Zeitschrift Neurosurgery veröffentlichte Serie mit 265 Meningeomen bei 244 Patienten schlägt zwei einfache Zusatzfragen vor: Ist im Tumorbett noch eine leuchtende Masse vorhanden? Leuchtet normal aussehendes Gewebe in der Umgebung?\n\nDas Tumorbett war bei 85,0 % der leuchtenden Tumoren frei. Ein Leuchten in normal aussehendem Gewebe war mit 61,8 % häufiger, vor allem bei Tumoren der Konvexität, der Falx und der hinteren Schädelgrube. Die Studie ist retrospektiv und beschreibt die Methode; prospektive Studien werden messen, wie viel sie zur langfristigen Kontrolle beiträgt."),
  ("Was bedeutet das vor einer Operation?", "5-ALA gibt dem Chirurgen eine weitere Möglichkeit, das Ergebnis vor dem Ende der Operation zu überprüfen. Zusammen mit Planung, Mikrochirurgie und MRT-Kontrollen unterstützt es das Ziel einer vollständigen und sicheren Entfernung, mit guten Aussichten auf eine dauerhafte Tumorkontrolle.")],
 perg_h="Fragen für das Arztgespräch",
 perguntas=["Ist die 5-ALA-Fluoreszenz für meinen Tumor geeignet?", "Welcher Grad der Entfernung ist bei der Lage meines Meningeoms möglich?", "Wie wird das Operationsergebnis meine Nachsorge bestimmen?"],
 est_h="Die Studien zu dieser Seite", est_p="Arbeiten aus dem Instituto de Neurologia de Curitiba (INC), Brasilien, von {a}, der die Meningeom-Operation mit 5-ALA dort 2018 eingeführt hat, und dem INC-Team.",
 resumo_link="Zusammenfassung auf gmontibeller.com", rev_link="Übersicht über 9 Studien zu 5-ALA beim Meningeom", pro_link="Fachliche Zusammenfassung", men_link="Patientenratgeber zu 5-ALA auf meningiomas.com.br",
 saiba="So funktioniert die Operation mit 5-ALA", guia_frase='Die <a href="{u}">5-ALA-Fluoreszenz</a> hilft, den Tumor während der Operation zu sehen.'),
}
# Quadro técnico na página de profissionais (perola extra de meningiomas).
PRO = {
"pt": ("5-ALA e grau de ressecção", ["Série do INC, 265 meningiomas (2018–2025): 95,8% positivos ao 5-ALA",
  "Leito tumoral: livre (85,0%) ou massa residual fluorescente (15,0%)", "Estruturas ao redor: livres ou tecido residual fluorescente de aspecto normal (61,8%)",
  "Massa residual em 7,5% dos Simpson I–II e 80,8% dos III–IV; em 7,0% com RM completa e 81,5% com RM incompleta", "Independente do grau OMS; complemento descritivo à escala de Simpson, a validar em estudos prospectivos",
  "Inspecionar com luz azul o campo, a dura-máter e o retalho ósseo ao final"]),
"en": ("5-ALA and resection grade", ["INC series, 265 meningiomas (2018–2025): 95.8% 5-ALA-positive",
  "Tumor bed: tumor-free (85.0%) or residual fluorescent mass (15.0%)", "Surrounding structures: free or residual fluorescent tissue of normal appearance (61.8%)",
  "Residual mass in 7.5% of Simpson I–II and 80.8% of III–IV; in 7.0% with complete and 81.5% with incomplete resection on MRI", "Independent of WHO grade; a descriptive adjunct to the Simpson grade, awaiting prospective validation",
  "Inspect the field, dura mater and bone flap under blue light at the end"]),
"es": ("5-ALA y grado de resección", ["Serie del INC, 265 meningiomas (2018–2025): 95,8% positivos al 5-ALA",
  "Lecho tumoral: libre (85,0%) o masa residual fluorescente (15,0%)", "Estructuras de alrededor: libres o tejido residual fluorescente de aspecto normal (61,8%)",
  "Masa residual en el 7,5% de los Simpson I–II y el 80,8% de los III–IV; en el 7,0% con RM completa y el 81,5% con RM incompleta", "Independiente del grado OMS; complemento descriptivo de la escala de Simpson, por validar en estudios prospectivos",
  "Inspeccionar con luz azul el campo, la duramadre y el colgajo óseo al final"]),
"de": ("5-ALA und Resektionsgrad", ["INC-Serie, 265 Meningeome (2018–2025): 95,8 % 5-ALA-positiv",
  "Tumorbett: tumorfrei (85,0 %) oder fluoreszierende Restmasse (15,0 %)", "Umgebende Strukturen: frei oder fluoreszierendes, normal aussehendes Restgewebe (61,8 %)",
  "Restmasse bei 7,5 % der Simpson-Grade I–II und 80,8 % der Grade III–IV; bei 7,0 % mit kompletter und 81,5 % mit inkompletter Resektion im MRT", "Unabhängig vom WHO-Grad; deskriptive Ergänzung zur Simpson-Skala, prospektive Validierung steht aus",
  "Am Ende Operationsfeld, Dura mater und Knochendeckel im blauen Licht inspizieren"]),
}
