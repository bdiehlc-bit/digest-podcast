import html
C="#1F3A5F"
def e(s): return html.escape(s, quote=True)
F="font-family:Arial,Helvetica,sans-serif;"
def item(n, destaque=False):
    t,r,p,v,d,l=n
    pre=f'<p style="margin:0 0 6px 0;{F}font-size:11px;font-weight:bold;letter-spacing:1px;color:{C};text-transform:uppercase;">Destaque</p>' if destaque else ''
    bg="#EEF2F7" if destaque else "#FFFFFF"
    bl=f"border-left:4px solid {C};" if destaque else ""
    pad="16px 18px"
    return (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="{bg}" style="margin:0 0 14px 0;"><tr><td bgcolor="{bg}" style="background-color:{bg};{bl}padding:{pad};">{pre}'
     f'<p style="margin:0 0 6px 0;{F}font-size:17px;line-height:1.35;font-weight:bold;color:{C};"><a href="{e(l)}" style="color:{C};text-decoration:none;">{e(t)}</a></p>'
     f'<p style="margin:0 0 8px 0;{F}font-size:14px;line-height:1.6;color:#222222;">{e(r)}</p>'
     f'<p style="margin:0 0 8px 0;{F}font-size:14px;line-height:1.6;color:#222222;"><b>Por que importa:</b> {e(p)}</p>'
     f'<p style="margin:0;{F}font-size:12px;line-height:1.5;color:#666666;">{e(v)} · {d} · <a href="{e(l)}" style="color:{C};">Ler a matéria</a></p></td></tr></table>')
def sec(name):
    return f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:10px 0 10px 0;"><tr><td style="border-top:2px solid {C};padding-top:10px;{F}font-size:13px;font-weight:bold;letter-spacing:1px;text-transform:uppercase;color:{C};">{name}</td></tr></table>'
VRTLB="https://www.vrt.be/vrtnws/nl/liveblog/partijvoorzitters-en-premier-komen-om-10-uur-weer-samen-mahdi-~1796023339820/"
D=("Atualização: conclave do orçamento termina o 1º dia sem acordo e sem ruptura; partidos voltam hoje às 10h",
 "O primeiro dia de negociação na residência Lambermont, na segunda, acabou depois das 22h sem acordo. Segundo a VRT, o clima foi calmo e ninguém abandonou a mesa. Por ora só negociam os presidentes de partido e o premiê; os vice-primeiros-ministros entram quando houver acordo. Prazo: 31 de dezembro, ou o governo cai.",
 "O resultado define impostos, benefícios e cortes de 2027 para quem vive na Bélgica — e a própria sobrevivência do governo De Wever.",
 "VRT NWS","07/12/2026",VRTLB)
BE=[
("Atualização: Groen pede a demissão de Verlinden; ministra sabia de busca desde outubro",
 "Segundo jornais citados pela VRT, a ministra da Justiça foi informada no início de outubro de uma busca ligada à investigação sobre a nomeação do novo chefe do SPF Justiça. Com isso, o Groen virou o último partido de oposição a pedir sua saída.",
 "O caso pressiona o CD&V e a coalizão justamente no meio do conclave do orçamento.",
 "VRT NWS","07/12/2026",VRTLB),
("Diesel fica mais barato na bomba a partir desta terça",
 "Segundo o SPF Economia, o preço máximo do diesel B7 cai 8,4 centavos, para 2,139 euros por litro, e o do B10 para 2,136 euros. O gasóleo de aquecimento também recua, para 1,2548 euro por litro (menos de 2.000 litros).",
 "Afeta direto quem abastece ou aquece a casa com gasóleo, comum na Valônia.",
 "RTBF","07/12/2026","https://www.rtbf.be/article/prix-de-l-energie-le-diesel-en-baisse-a-la-pompe-a-partir-de-mardi-11826363"),
("Rede elétrica belga registra desequilíbrio inesperado na segunda à noite",
 "Segundo a Elia, por volta das 17h a rede teve déficit de 923 MW, e o operador pagou 14.400 euros por MWh para reequilibrá-la, o segundo maior preço já registrado. A Elia diz que o abastecimento não esteve em risco e que o custo fica com os agentes do mercado, não com o consumidor.",
 "Mostra a fragilidade das reservas do sistema elétrico em pleno inverno.",
 "RTBF","07/12/2026","https://www.rtbf.be/article/le-reseau-electrique-belge-a-enregistre-un-desequilibre-inattendu-11826760"),
("Valônia muda a prova teórica da carteira de motorista",
 "Desde 19 de novembro, o candidato à carteira B tem 20 segundos por questão (antes eram 15), pode ir até o fim mesmo já reprovado e recebe a correção no final. Continuam 50 questões, com 41 pontos para passar, anunciou o ministro wallon François Desquesnes.",
 "Útil para quem tira ou vai tirar a carteira belga na Valônia, inclusive filhos adolescentes.",
 "RTBF","07/12/2026","https://www.rtbf.be/article/changement-pour-le-permis-de-conduire-theorique-plus-de-temps-pour-repondre-et-un-corrige-a-la-fin-de-l-examen-11826342"),
("Action vai abrir lojas belgas aos domingos de manhã a partir de abril",
 "A rede não disse quantas das mais de 230 lojas no país vão abrir, sempre até 12h30. O acordo coletivo assinado com o sindicato BBTK prevê 150% do salário no domingo e aumenta os vales-refeição em 2 euros.",
 "Sinaliza a abertura do comércio belga aos domingos, ainda rara no país.",
 "VRT NWS","07/12/2026","https://www.vrt.be/vrtnws/nl/2026/12/07/deel-van-belgische-winkels-action-opent-vanaf-april-ook-op-zonda/"),
("Deputado bruxelense Mustapha Akouz deixa o PS e entra no MR",
 "Ex-presidente do CPAS de Anderlecht, Akouz foi apresentado por Georges-Louis Bouchez pouco antes do conclave. Ele criticou a guinada do PS à esquerda e o tom agressivo do partido.",
 "Reforça o MR em Bruxelas e acirra a rivalidade com o PS, principal força da oposição federal.",
 "La Libre","07/12/2026","https://www.lalibre.be/belgique/politique-belge/2026/12/07/le-depute-bruxellois-mustapha-akouz-quitte-le-ps-et-rejoint-le-mr-IHHOHT6DBNESXFWFLLUOJPN3FE/"),
]
BR=[
("Pacote fiscal de Lula e Trabuco corta 30% das emendas e dos fundos eleitoral e partidário",
 "A segunda etapa do ajuste prevê corte de 30% em emendas, fundos partidário e eleitoral e custeio (exceto saúde e educação), teto de 1,8% para o crescimento real dos gastos via PEC e economia de R$ 78,4 bilhões em 2027. A meta é resultado primário de 0,5% do PIB no ano que vem.",
 "É o principal teste do novo mandato no Congresso, que resiste a cortar as próprias verbas.",
 "Exame","07/12/2026","https://exame.com/brasil/pacote-fiscal-preve-corte-de-30-em-gastos-de-custeio-emendas-e-fundos-eleitoral-e-partidario/"),
("Governo vai cobrar IOF sobre LCI e LCA, com efeito de 5% de imposto de renda",
 "Por decreto, o IOF incidirá sobre novas aplicações de pessoas físicas nesses títulos isentos, sem atingir o estoque. A arrecadação estimada é de R$ 4 bilhões em 2027. É a segunda tentativa: uma MP de 2025 com o mesmo objetivo caducou.",
 "Muda a conta de quem investe no Brasil em LCI e LCA, populares entre brasileiros no exterior.",
 "Exame","07/12/2026","https://exame.com/brasil/governo-lula-vai-cobrar-iof-sobre-lci-e-lca-com-tributacao-equivalente-a-5-de-ir/"),
("A menos de um mês da posse, Lula definiu só dois ministros",
 "Segundo a CNN Brasil, estão confirmados apenas Luiz Carlos Trabuco na Fazenda e Geraldo Alckmin no novo Ministério da Segurança Pública. Camilo Santana é dado como quase certo na Casa Civil, e União Brasil e MDB negociam espaço.",
 "A montagem do ministério mostra com quais partidos Lula vai governar no quarto mandato.",
 "CNN Brasil","08/12/2026","https://www.cnnbrasil.com.br/politica/a-menos-de-um-mes-da-posse-lula-definiu-apenas-dois-ministros-da-esplanada/"),
("STF julga pedido de segundo turno no Rio; Gilmar diverge e placar está 2 a 1",
 "O PSD quer segundo turno entre Eduardo Paes e Douglas Ruas, que chegou a 50,88% após a anulação dos votos de Garotinho. O relator Zanin e Moraes votaram por arquivar o pedido; Gilmar Mendes defendeu analisar o caso. O julgamento virtual vai até o dia 15.",
 "Pode mudar quem governa o segundo maior estado do país a partir de janeiro.",
 "Exame","07/12/2026","https://exame.com/brasil/eleicao-no-rio-gilmar-mendes-quer-que-stf-discuta-segundo-turno-entre-eduardo-paes-e-douglas-ruas/"),
("Crise no PL se agrava e opõe família Bolsonaro a Valdemar",
 "Carlos Bolsonaro acusou o partido de permitir ataques à família e disse que a meta seria absorver o nome Bolsonaro. Valdemar Costa Neto planeja ir aos EUA nesta semana para encontrar Eduardo, segundo a CNN Brasil.",
 "Define quem lidera a oposição a Lula e afeta a disputa pelo comando do Congresso.",
 "CNN Brasil","08/12/2026","https://www.cnnbrasil.com.br/politica/crise-no-pl-se-agrava-e-expoe-dilema-sobre-o-futuro-do-bolsonarismo/"),
]
TEC=[
("Tesla e SpaceX desistem da fusão por divergência sobre valor",
 "Em documento regulatório, a Tesla informou que os comitês especiais das duas empresas não chegaram a acordo sobre os termos, incluindo a avaliação. As ações da Tesla eram esperadas em queda de cerca de 9% na abertura.",
 "Encerra o plano de unir os negócios de IA, foguetes e carros de Musk sob o mesmo teto.",
 "TechCrunch","07/12/2026","https://techcrunch.com/2026/12/07/tesla-spacex-call-off-merger-over-disagreements-on-valuation/"),
("OpenAI pede arquivamento de ações sobre ataque a escola no Canadá",
 "A empresa diz que não tinha obrigação legal de alertar a polícia sobre a atiradora de Tumbler Ridge, cuja conta havia banido em 2025. Uma juíza americana rejeitou o pedido de sigilo e liberou trechos das conversas com o ChatGPT.",
 "Pode definir a responsabilidade das empresas de IA sobre o que usuários fazem com os chatbots.",
 "TechCrunch","07/12/2026","https://techcrunch.com/2026/12/07/openai-moves-to-dismiss-school-shooting-lawsuits-after-judge-rejects-bid-to-seal-chatgpt-conversations/"),
("Suno propõe selo para músicas de IA com participação humana",
 "O CEO Mikey Shulman quer que faixas feitas a partir de um único comando sejam sinalizadas, enquanto as criadas com vários comandos contariam como tendo participação humana. A proposta vem depois de o YouTube cortar pagamentos a faixas totalmente geradas por IA.",
 "A briga sobre o que é música 'de IA' vai decidir quem recebe nas plataformas de streaming.",
 "TechCrunch","07/12/2026","https://techcrunch.com/2026/12/07/suno-wants-to-redefine-what-counts-as-ai-generated-music-with-new-label/"),
("Expansão de data centers de IA na Europa esbarra na falta de investimento em água",
 "Segundo a Comissão Europeia, a UE precisa de 23 bilhões de euros a mais por ano só para cumprir as leis de água já existentes, enquanto Bruxelas quer ao menos triplicar a capacidade de data centers em cinco a sete anos. Em 2025, esses centros usaram 76 bilhões de litros.",
 "Água e energia podem limitar onde a Europa consegue instalar a infraestrutura de IA.",
 "Euronews","08/12/2026","https://www.euronews.com/2026/12/08/europes-ai-buildout-faces-growing-water-infrastructure-investment-gap"),
]
ECO=[
("Trump ameaça tirar tropas da Europa e cortar ajuda à Ucrânia se houver shutdown",
 "Segundo a VRT, Trump disse que será obrigado a deslocar tropas se os democratas provocarem uma paralisação do governo; um memorando do Pentágono citado pelo Wall Street Journal fala em suspender o apoio à Ucrânia. O financiamento atual vence nesta sexta.",
 "Mexe diretamente com a segurança europeia e com a guerra na Ucrânia.",
 "VRT NWS","08/12/2026","https://www.vrt.be/vrtnws/nl/2026/12/08/trump-troepen-weghalen-europa-oekraine-shutdown/"),
("UE afrouxa regras de fusões para criar 'campeãs globais'",
 "A Comissão Europeia adotou novas diretrizes de concentração, a maior revisão em cerca de 20 anos, que entram em vigor em 1º de janeiro. Bruxelas diz que ainda vai barrar negócios que elevem preços.",
 "Pode abrir caminho para fusões em setores como telecomunicações e bancos, com efeito sobre preços ao consumidor.",
 "Euronews","07/12/2026","https://www.euronews.com/2026/12/07/eu-loosens-merger-rules-to-help-companies-become-global-champions"),
("Exportações da China sobem 30,2% em novembro",
 "O superávit comercial do mês foi de US$ 117,5 bilhões, e o saldo com a UE subiu para US$ 34,8 bilhões. No ano, o superávit chega a US$ 1,16 trilhão, perto do recorde.",
 "Aumenta a pressão por proteção comercial na Europa contra produtos chineses.",
 "Euronews","08/12/2026","https://www.euronews.com/2026/12/08/chinas-exports-surge-nearly-a-third-as-trade-surplus-nears-another-record"),
("Lufthansa oferece 2,55 bilhões de euros por 100% da TAP",
 "O governo português disse que a privatização total deve acontecer já. Hoje o acordo prevê 44,9% para a Lufthansa e 50,1% para o Estado; oposição e trabalhadores da TAP resistem.",
 "A TAP é uma das principais pontes aéreas entre a Europa e o Brasil.",
 "Euronews","07/12/2026","https://www.euronews.com/2026/12/07/lufthansa-offers-2552bn-for-tap-as-portuguese-government-urges-full-immediate-privatisatio"),
]
allitems=[D]+BE+BR+TEC+ECO
n=len(allitems); m=len({x[3] for x in allitems})
pod=f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#EEF2F7" style="margin:0 0 14px 0;"><tr><td bgcolor="#EEF2F7" style="background-color:#EEF2F7;padding:14px 18px;"><p style="margin:0 0 10px 0;{F}font-size:14px;color:#222222;"><b>Ouvir o resumo desta edição</b> · 5:29 min, com Ana e Leo</p><table role="presentation" cellpadding="0" cellspacing="0" border="0" bgcolor="{C}"><tr><td bgcolor="{C}" style="background-color:{C};padding:10px 18px;"><a href="https://bdiehlc-bit.github.io/digest-podcast/?ep=2026-12-08" style="{F}font-size:14px;font-weight:bold;color:#FFFFFF;text-decoration:none;">Ouvir agora</a></td></tr></table></td></tr></table>'
out=('<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body style="margin:0;padding:0;background-color:#FFFFFF;">'
 '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#FFFFFF"><tr><td align="center" bgcolor="#FFFFFF" style="background-color:#FFFFFF;padding:16px 8px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="max-width:640px;"><tr><td>'
 f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="{C}"><tr><td bgcolor="{C}" style="background-color:{C};padding:20px 22px;"><p style="margin:0;{F}font-size:24px;font-weight:bold;color:#FFFFFF;">Digest Diário</p><p style="margin:4px 0 0 0;{F}font-size:14px;color:#FFFFFF;">Terça-feira, 8 de dezembro de 2026</p></td></tr></table>'
 f'<p style="margin:14px 0 16px 0;{F}font-size:13px;color:#555555;">{n} notícias de {m} veículos · últimas 24 horas (07/12 09h15 a 08/12 09h15, horário de Bruxelas)</p>'
 + pod + item(D,True) + sec("Bélgica") + "".join(item(x) for x in BE) + sec("Brasil") + "".join(item(x) for x in BR)
 + sec("Tecnologia e IA") + "".join(item(x) for x in TEC) + sec("Economia e mundo") + "".join(item(x) for x in ECO)
 + f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin-top:8px;"><tr><td style="border-top:1px solid #DDDDDD;padding-top:12px;{F}font-size:12px;line-height:1.5;color:#777777;">Montado automaticamente. Cada notícia foi conferida na fonte ou em segunda fonte. Ouça também no seu app de podcast: https://bdiehlc-bit.github.io/digest-podcast/feed.xml</td></tr></table>'
 '</td></tr></table></td></tr></table></body></html>')
open('email.html','w',encoding='utf-8').write(out)
print(n,m,len(out))
