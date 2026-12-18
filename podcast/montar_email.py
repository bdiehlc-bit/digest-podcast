import html
A='https://'
D=("Atualização: De Wever abre caminho para eleições antecipadas via revisão da Constituição",
"Na Câmara, na quinta, o premiê demissionário disse que, sem maioria viável, cabe à população voltar a se pronunciar, e escolheu o artigo 195 da Constituição. A declaração de revisão constitucional, aprovada por maioria simples na Câmara e no Senado, dissolve automaticamente as duas casas, e as eleições têm de ocorrer em até 40 dias. Os debates seguem em janeiro, com votação provavelmente em março; até lá, o governo cuida só de assuntos correntes.",
"Sem governo pleno por meses, ficam congeladas decisões federais sobre impostos, pensões e orçamento, e a lista de artigos a rever pode reabrir o debate sobre uma nova reforma do Estado.",
"RTBF","17/12/2026","www.rtbf.be/article/bart-de-wever-annonce-l-activation-de-l-article-195-de-la-constitution-etape-vers-des-elections-que-dit-il-11831710")
S=[("Bélgica",[
("Mesmo demissionária, Câmara aprova cuidadores, antidrones e texto sobre a Engie",
"Atualização: os cuidadores familiares (aidants proches) tiveram o regime especial prorrogado até o fim de 2029, com seguro-desemprego de até 48 meses, a um custo estimado de €31 milhões em quatro anos. Também passaram a lei que autoriza bloqueadores de drones em aeroportos, portos, hospitais, prisões e sites nucleares, o adiamento de seis meses no reembolso aos CPAS e um texto que dá segurança jurídica às negociações nucleares com a Engie.",
"Regras sociais com prazo em 1º de janeiro foram resolvidas, apesar da crise política, e a oposição contesta que a Engie seja assunto corrente.",
"La Libre","17/12/2026","www.lalibre.be/belgique/politique-belge/2026/12/17/la-chambre-approuve-la-loi-anti-drones-PUFPY4UJHJA5RGR7JT5G2MRM2M/"),
("Parlamento valão aprova orçamento com déficit maior em 2027",
"O orçamento regional passou na madrugada de sexta, com votos da maioria MR-Engagés e oposição contra. O déficit previsto para 2027 é de €1,351 bilhão, acima do €1,124 bilhão projetado no início da legislatura; a meta de equilíbrio em 2029 foi mantida, com trajetória mais frouxa.",
"Orçamento da região onde o leitor mora define serviços e ajudas valões no próximo ano.",
"La Libre","18/12/2026","www.lalibre.be/belgique/politique-belge/2026/12/18/necessite-dun-cote-austerite-de-lautre-le-parlement-wallon-adopte-definitivement-son-budget-regional-WZ3DSZOE5FE5FNWVQ7R2SAYL7U/"),
("Sindicatos acusam governo valão de forçar reforma das ajudas ao emprego (APE)",
"As APE somam €1,3 bilhão e sustentam quase 70.000 empregos em mais de 3.900 empregadores; o governo quer economizar €217 milhões até 2029 e incluir a reforma no décret-programme. A frente sindical, reunida em Namur, estima até 8.600 postos em tempo integral ameaçados e pede adiamento.",
"Atinge creches, ajuda domiciliar, CPAS e associações na Valônia, serviços usados no dia a dia.",
"RTBF","17/12/2026","www.rtbf.be/article/reforme-des-ape-les-syndicats-denoncent-un-passage-en-force-du-gouvernement-wallon-11831711"),
("Hackers roubam dados de filiados da Solidaris Brabant",
"Foram levados nomes, números do registro nacional, contatos, números de filiação e contas bancárias. A mutualidade suspendeu os serviços online da regional Brabant enquanto investiga e pede atenção a e-mails, SMS e ligações que solicitem dados ou pagamentos.",
"Quem é filiado à Solidaris na região deve redobrar o cuidado com tentativas de golpe.",
"VRT NWS","18/12/2026","www.vrt.be/vrtnws/nl/2026/12/18/hackers-stelen-gegevens-van-leden-solidaris-brabant-kijk-uit-vo/"),
("Compra de mais 11 caças F-35 sai da pauta do Conselho de Ministros",
"Segundo fontes ouvidas pela Belga, o tema exige discussão aprofundada e arbitragem política, o que não cabe numa reunião eletrônica. O presidente do CD&V, Sammy Mahdi, defendeu contenção por se tratar de governo demissionário e falou em custo de quase quatro bilhões de euros; os aviões se somariam aos 34 já encomendados.",
"Mostra os limites do governo em assuntos correntes para gastos bilionários de defesa.",
"RTBF","17/12/2026","www.rtbf.be/article/l-achat-des-onze-f-35-finalement-pas-examine-vendredi-en-conseil-des-ministres-11831865"),
("Ministra da Justiça Verlinden é ouvida por 12 horas no caso i-Police",
"Segundo o Het Nieuwsblad, confirmado pela VRT, a ministra demissionária foi interrogada sobre o contrato de €299 milhões do projeto de informática policial com a Sopra Steria, assinado em 2021 quando era ministra do Interior. Ela não foi colocada como suspeita e diz não ter errado; a investigação apura possível desvio de recursos e conflito de interesses.",
"Investigação envolve uma ministra federal em plena crise de governo.",
"VRT NWS","17/12/2026","www.vrt.be/vrtnws/nl/2026/12/17/verlinden/"),
]),("Brasil",[
("Congresso aprova Orçamento de 2027 com recorde de R$ 68,7 bi em emendas",
"A peça prevê teto de gastos primários de R$ 2,56 trilhões e mais R$ 16,7 bilhões para o Bolsa Família cobrir reajuste de 15,04%. O corte de 10% nas emendas aprovado em emenda constitucional ainda não está refletido nos números.",
"Define o espaço fiscal do primeiro ano do novo mandato de Lula e o peso do Congresso no gasto.",
"CNN Brasil","17/12/2026","www.cnnbrasil.com.br/politica/congresso-aprova-orcamento-de-2027-com-recorde-de-r-687-bi-em-emendas/"),
("Atualização: Fux restabelece diplomação de Deltan após TSE formar maioria contra candidatura",
"O TSE chegou a quatro votos para negar o registro e anular os votos da chapa, mas o julgamento parou com pedido de vista de André Mendonça. Um ministro do TSE suspendeu a diplomação, e à noite Fux, do STF, tornou essa decisão sem efeito; a palavra final depende do plenário do TSE.",
"O caso opõe tribunais superiores e define uma cadeira do Paraná no Senado.",
"CNN Brasil","17/12/2026","www.cnnbrasil.com.br/politica/fux-suspende-decisao-de-ministro-do-tse-e-restabelece-diplomacao-de-deltan/"),
("Moraes reduz penas de 37 condenados pelo 8 de Janeiro",
"Primeira aplicação da Lei da Dosimetria, validada pelo STF por 8 a 2: em 22 casos, penas de 14 anos caíram para 9 anos e 6 meses. Moraes priorizou presos e penas menores; Bolsonaro fica para depois.",
"Primeiro efeito prático da nova lei sobre os condenados pela tentativa de golpe.",
"O Antagonista","17/12/2026","oantagonista.com.br/brasil/moraes-reduz-penas-de-37-condenados-pelo-8-de-janeiro/"),
("Atualização: STF forma maioria para manter reforma tributária em 1º de janeiro",
"Seis ministros acompanharam Dias Toffoli, que rejeitou pedidos de CNA, CNC e CNT para adiar o início. Em 1º de janeiro de 2027, a CBS começa a substituir PIS/Cofins, numa transição que vai até 2033; o julgamento virtual termina nesta sexta.",
"Confirma o calendário da maior mudança nos impostos sobre consumo do país.",
"Jovem Pan","17/12/2026","jovempan.com.br/politica/stf-forma-maioria-para-manter-inicio-da-reforma-tributaria-em-1o-de-janeiro/"),
("Lula escolhe novos comandantes da Marinha e da Aeronáutica",
"Segundo a CNN Brasil, com base em pessoas próximas ao presidente, o almirante Arthur Fernando Bettega Corrêa deve comandar a Marinha e o tenente-brigadeiro Walcyr Josué de Castilho Araújo, a FAB. No Exército, a sucessão segue indefinida.",
"Completa a troca na Defesa, depois da escolha de Márcio Elias Rosa como ministro.",
"CNN Brasil","17/12/2026","www.cnnbrasil.com.br/politica/lula-escolhe-novos-comandantes-da-marinha-e-da-aeronautica/"),
]),("Tecnologia e IA",[
("UE multa TikTok em €1,91 bilhão e manda mudar recursos viciantes",
"É a maior multa já aplicada sob a Lei de Serviços Digitais. A Comissão quer o fim de rolagem infinita, reprodução automática e feeds muito personalizados, além de bloqueio noturno para crianças; o TikTok tem até o fim de maio de 2027 para apresentar um plano e vai recorrer.",
"Pode mudar o aplicativo usado por milhões de europeus, inclusive na Bélgica, e marca a linha dura de Bruxelas com as plataformas.",
"Euronews","17/12/2026","www.euronews.com/2026/12/17/eu-fines-tiktok-191-billion-and-orders-overhaul-of-addictive-features"),
("EUA querem exigir que chips contrabandeados para a China possam ser desligados",
"Em audiência tensa no Senado, o secretário de Comércio Howard Lutnick disse preparar regra que obrigue fabricantes a embutir um software que desative chips restritos que cheguem à China, com vigência no próximo mês. O TechCrunch aponta que fabricantes devem resistir.",
"Afeta a cadeia global de chips de IA e a disputa tecnológica entre EUA e China.",
"TechCrunch","17/12/2026","techcrunch.com/2026/12/17/lutnick-says-he-will-require-tech-to-brick-chips-and-gpus-smuggled-into-china/"),
("Francesa Mistral lança dois modelos abertos para rivalizar com a China",
"Os novos Mistral Nano e Mistral Flash 5 foram treinados do zero em parceria com a Nvidia e têm pesos abertos. Segundo a empresa, o Flash 5 tem 422 bilhões de parâmetros e o Nano roda numa única GPU H100.",
"A principal aposta europeia em IA tenta reduzir a dependência de modelos americanos e chineses.",
"TechCrunch","17/12/2026","techcrunch.com/2026/12/17/mistral-takes-aim-at-chinas-open-ai-dominance-with-two-new-models/"),
]),("Economia e mundo",[
("BCE sobe juros pela terceira vez no ano: taxa de depósito vai a 2,75%",
"A alta de 0,25 ponto vale a partir de 23 de dezembro; a taxa principal de refinanciamento vai a 2,90%. As projeções indicam inflação média de 3,1% em 2026 e 2027 e crescimento de 1,1% em 2026, e o banco não se compromete com novas altas.",
"Encarece crédito, financiamento imobiliário e empréstimos com taxa variável na Bélgica.",
"Euronews","17/12/2026","www.euronews.com/2026/12/17/ecb-raises-interest-rates-for-third-time-in-2026-as-energy-shock-keeps-inflation-high"),
("Banco do Japão eleva juros ao maior nível em 31 anos",
"A taxa básica subiu de 1,25% para cerca de 1,5%, citando demanda forte, iene fraco e energia mais cara por causa da guerra no Irã. Foi a terceira alta do ano.",
"Juros mais altos no Japão mexem com câmbio e fluxos de capital nos mercados globais.",
"Euronews","18/12/2026","www.euronews.com/2026/12/18/japans-central-bank-raises-benchmark-interest-rate-in-bid-to-stabilise-inflation-marking-n"),
("Petróleo sobe pelo segundo dia após ataques a petroleiros",
"O Brent chegou a US$ 87,79, alta de 1,9%, depois de subir 3,6% na véspera. Drones atingiram navios perto de Basra, no Iraque, e um petroleiro ligado à Arábia Saudita afundou no golfo de Áden.",
"Pressiona combustível e energia na Europa, já no centro da alta dos juros.",
"Euronews","17/12/2026","www.euronews.com/2026/12/17/oil-prices-climb-for-second-day-as-tanker-attacks-fuel-supply-fears"),
("Ciberataque contra a Orlen afeta Polônia, Lituânia e República Tcheca",
"A petroleira polonesa suspendeu negociação de gás na bolsa de energia e fechou por precaução seus 30 postos na Lituânia. Segundo a AFP, com base em fonte anônima, um grupo russo estaria por trás; nem governo nem empresa confirmam.",
"Mais um alerta sobre ataques híbridos a infraestrutura crítica europeia.",
"Euronews","18/12/2026","www.euronews.com/2026/12/18/cyberattack-on-polish-oil-giant-orlen-disrupts-operations-in-three-european-countries"),
("Rússia instala míssil intercontinental Yars em silo e eleva tensão em Kaliningrado",
"O Ministério da Defesa russo divulgou imagens do carregamento do míssil, com capacidade nuclear, numa unidade de Kozelsk. O Kremlin acusou países europeus de atividades hostis contra Kaliningrado, onde o ISW relata aumento de voos militares desde 9 de dezembro.",
"Sinal de escalada na fronteira leste da OTAN, que pesa na segurança e nos gastos de defesa europeus.",
"Fox News","17/12/2026","www.foxnews.com/world/russia-loads-nuclear-capable-icbm-silo-kremlin-warns-kaliningrad-troops-deployed"),
])]
e=lambda s: html.escape(s, quote=True)
def card(t,r,p,v,d,l,bg="#FFFFFF",dest=False):
    l=A+l
    head='<p style="margin:0 0 6px 0;font-family:Arial,Helvetica,sans-serif;font-size:11px;font-weight:bold;letter-spacing:1px;color:#1F3A5F;text-transform:uppercase;">Destaque</p>' if dest else ''
    bl='border-left:4px solid #1F3A5F;' if dest else ''
    return f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="{bg}" style="margin:0 0 14px 0;"><tr><td bgcolor="{bg}" style="background-color:{bg};{bl}padding:16px 18px;">{head}<p style="margin:0 0 6px 0;font-family:Arial,Helvetica,sans-serif;font-size:17px;line-height:1.35;font-weight:bold;color:#1F3A5F;"><a href="{e(l)}" style="color:#1F3A5F;text-decoration:none;">{e(t)}</a></p><p style="margin:0 0 8px 0;font-family:Arial,Helvetica,sans-serif;font-size:14px;line-height:1.6;color:#222222;">{e(r)}</p><p style="margin:0 0 8px 0;font-family:Arial,Helvetica,sans-serif;font-size:14px;line-height:1.6;color:#222222;"><b>Por que importa:</b> {e(p)}</p><p style="margin:0;font-family:Arial,Helvetica,sans-serif;font-size:12px;line-height:1.5;color:#666666;">{e(v)} · {d} · <a href="{e(l)}" style="color:#1F3A5F;">Ler a matéria</a></p></td></tr></table>\n'
n=1+sum(len(x[1]) for x in S); vs={D[3]}|{i[3] for _,it in S for i in it}
o='<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body style="margin:0;padding:0;background-color:#FFFFFF;">\n<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#FFFFFF"><tr><td align="center" bgcolor="#FFFFFF" style="background-color:#FFFFFF;padding:16px 8px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="max-width:640px;"><tr><td>\n'
o+='<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#1F3A5F"><tr><td bgcolor="#1F3A5F" style="background-color:#1F3A5F;padding:20px 22px;"><p style="margin:0;font-family:Arial,Helvetica,sans-serif;font-size:24px;font-weight:bold;color:#FFFFFF;">Digest Diário</p><p style="margin:4px 0 0 0;font-family:Arial,Helvetica,sans-serif;font-size:14px;color:#FFFFFF;">Sexta-feira, 18 de dezembro de 2026</p></td></tr></table>\n'
o+=f'<p style="margin:14px 0 16px 0;font-family:Arial,Helvetica,sans-serif;font-size:13px;color:#555555;">{n} notícias de {len(vs)} veículos · últimas 24 horas (17/12 às 09h15 a 18/12 às 09h15, horário de Bruxelas)</p>\n'
o+='<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#EEF2F7" style="margin:0 0 14px 0;"><tr><td bgcolor="#EEF2F7" style="background-color:#EEF2F7;padding:14px 18px;"><p style="margin:0 0 10px 0;font-family:Arial,Helvetica,sans-serif;font-size:14px;color:#222222;"><b>Ouvir o resumo desta edição</b> · 5:18 min, com Ana e Leo</p><table role="presentation" cellpadding="0" cellspacing="0" border="0" bgcolor="#1F3A5F"><tr><td bgcolor="#1F3A5F" style="background-color:#1F3A5F;padding:10px 18px;"><a href="https://bdiehlc-bit.github.io/digest-podcast/?ep=2026-12-18" style="font-family:Arial,Helvetica,sans-serif;font-size:14px;font-weight:bold;color:#FFFFFF;text-decoration:none;">Ouvir agora</a></td></tr></table></td></tr></table>\n'
o+=card(*D,bg="#EEF2F7",dest=True)
for sec,it in S:
    o+=f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:10px 0 10px 0;"><tr><td style="border-top:2px solid #1F3A5F;padding-top:10px;font-family:Arial,Helvetica,sans-serif;font-size:13px;font-weight:bold;letter-spacing:1px;text-transform:uppercase;color:#1F3A5F;">{sec}</td></tr></table>\n'
    for i in it: o+=card(*i)
o+='<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin-top:8px;"><tr><td style="border-top:1px solid #DDDDDD;padding-top:12px;font-family:Arial,Helvetica,sans-serif;font-size:12px;line-height:1.5;color:#777777;">Montado automaticamente. Cada notícia foi conferida na fonte ou em segunda fonte. Ouça também no seu app de podcast: https://bdiehlc-bit.github.io/digest-podcast/feed.xml</td></tr></table>\n</td></tr></table></td></tr></table></body></html>'
open('email.html','w',encoding='utf-8').write(o); print(n,len(vs),sorted(vs),len(o))
