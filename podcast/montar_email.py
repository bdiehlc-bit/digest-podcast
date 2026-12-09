import html
C="#1F3A5F"
def e(s): return html.escape(s, quote=True)
def item(t,r,p,v,d,l,bg="#FFFFFF",dest=False):
    head = f'<p style="margin:0 0 6px 0;font-family:Arial,Helvetica,sans-serif;font-size:11px;font-weight:bold;letter-spacing:1px;color:{C};text-transform:uppercase;">Destaque</p>' if dest else ''
    td_style = f'background-color:#EEF2F7;border-left:4px solid {C};padding:16px 18px;' if dest else 'background-color:#FFFFFF;padding:16px 18px;'
    bgc = "#EEF2F7" if dest else "#FFFFFF"
    return (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="{bgc}" style="margin:0 0 14px 0;"><tr><td bgcolor="{bgc}" style="{td_style}">{head}'
     f'<p style="margin:0 0 6px 0;font-family:Arial,Helvetica,sans-serif;font-size:17px;line-height:1.35;font-weight:bold;color:{C};"><a href="{e(l)}" style="color:{C};text-decoration:none;">{e(t)}</a></p>'
     f'<p style="margin:0 0 8px 0;font-family:Arial,Helvetica,sans-serif;font-size:14px;line-height:1.6;color:#222222;">{e(r)}</p>'
     f'<p style="margin:0 0 8px 0;font-family:Arial,Helvetica,sans-serif;font-size:14px;line-height:1.6;color:#222222;"><b>Por que importa:</b> {e(p)}</p>'
     f'<p style="margin:0;font-family:Arial,Helvetica,sans-serif;font-size:12px;line-height:1.5;color:#666666;">{e(v)} · {d} · <a href="{e(l)}" style="color:{C};">Ler a matéria</a></p></td></tr></table>')
def sec(n): return f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:10px 0 10px 0;"><tr><td style="border-top:2px solid {C};padding-top:10px;font-family:Arial,Helvetica,sans-serif;font-size:13px;font-weight:bold;letter-spacing:1px;text-transform:uppercase;color:{C};">{n}</td></tr></table>'

D=("Atualização: conclave do orçamento entra no 2º dia sem acordo",
"Os presidentes dos cinco partidos da coalizão federal deixaram o Lambermont, residência do premiê Bart De Wever, na noite de terça sem comentar as negociações. As conversas devem ser retomadas nesta quarta, provavelmente à tarde. O objetivo é um esforço orçamentário de 10 bilhões de euros até 2029, e De Wever já avisou que, sem consenso até 1º de janeiro, o governo pode cair.",
"O desfecho define impostos, benefícios e até a possibilidade de eleições antecipadas na Bélgica.",
"La Libre","08/12/2026","https://www.lalibre.be/belgique/politique-belge/2026/12/08/crise-gouvernementale-des-elections-anticipees-en-2027-le-ps-promet-la-coalition-la-plus-progressiste-possible-S25JH2JSGVB6RJYD6DHSOI5UBY/")
BE=[
("Governo estuda novos bônus do Estado com imposto de 15%",
"Segundo o De Tijd, com confirmação de fontes do governo à Belga, está na mesa do conclave a emissão de títulos públicos com precompte mobilier de 15%, em vez dos 30% habituais. O modelo é o bônus de 2023, de um ano, que captou 22 bilhões de euros; a nova versão teria prazo maior e volume limitado.",
"Se sair do papel, é uma aplicação com tributação reduzida para quem tem poupança na Bélgica.",
"La Libre","08/12/2026","https://www.lalibre.be/economie/conjoncture/2026/12/08/le-gouvernement-envisage-de-nouveaux-bons-detat-a-15-de-precompte-mobilier-KEH3KNCJURF7LIT6X2EAIBPD2I/"),
("AG Insurance relata incidente e possível vazamento de dados de clientes",
"A seguradora informou um incidente de cibersegurança em sistemas de apoio na nuvem. Cópias de dados como nome, endereço e e-mail podem ter vazado e, para um número limitado de pessoas, também conta bancária ou número do registro nacional. Contratos e dados médicos não teriam sido afetados; o número de clientes atingidos ainda não é conhecido.",
"Quem é cliente da AG deve redobrar a atenção a e-mails e mensagens de phishing nas próximas semanas.",
"RTBF","08/12/2026","https://www.rtbf.be/article/incident-informatique-chez-ag-insurance-des-copies-de-donnees-de-clients-pourraient-avoir-fait-l-objet-d-une-fuite-11826962"),
("SNCB muda horários no domingo, com nova estação no Brabant valão",
"Com a primeira fase do novo plano de transporte, abre a estação Braine-Alliance, entre Braine-l'Alleud e Lillois, e a linha S4, vinda de Aalst, passa a ir até Louvain-la-Neuve. Várias linhas ganham trens mais tarde, inclusive entre Bruxelles-Luxembourg e o aeroporto de Bruxelas.",
"Muda a rotina de quem usa trem no Brabant valão; vale conferir o trajeto antes de domingo.",
"La Libre","09/12/2026","https://www.lalibre.be/belgique/mobilite/2026/12/09/nouvelle-gare-horaires-tardifs-des-changements-a-la-sncb-des-ce-dimanche-WJKRMXNM3RDBJJQKIGWBL633FM/"),
("Acordo nuclear com a Engie deve atrasar outra vez",
"O ministro da Energia, Mathieu Bihet, disse em comissão da Câmara que não pode garantir um acordo com a Engie até a meta de 12 de dezembro para assumir o parque nuclear belga. Segundo ele, o governo segue determinado, mas não a qualquer preço, e a ambição nuclear não depende só da Engie.",
"O futuro das centrais pesa no preço e na segurança do fornecimento de energia no país.",
"La Libre","08/12/2026","https://www.lalibre.be/economie/conjoncture/2026/12/08/reprise-du-nucleaire-belge-le-gouvernement-pret-a-revoir-une-nouvelle-fois-son-calendrier-6WWLA7XZSNFDVCJKFBVFMEFNBQ/"),
("Bélgica bate recorde de importação de eletricidade em 2026",
"Segundo análise do De Tijd com dados da ENTSO-E, citada pela Belga, o país importou mais de 31,5 TWh entre 1º de janeiro e 7 de dezembro, mais de 37% acima do mesmo período de 2025. A principal causa foi a parada de Doel 4 e Tihange 3 para manutenção entre abril e o início de novembro.",
"Depender mais de importação deixa a conta de luz mais exposta aos preços do mercado europeu.",
"La Libre","09/12/2026","https://www.lalibre.be/economie/conjoncture/2026/12/09/la-belgique-na-jamais-importe-autant-delectricite-quen-2026-EB2YKF3SWVAQBEFK7Z36OPT4SY/"),
("Comissão aprova o futuro Ministério Público financeiro nacional",
"A comissão de Justiça da Câmara aprovou em primeira leitura o projeto que cria uma seção de crimes financeiros dentro do Ministério Público federal, voltada a fraude fiscal, fraude social organizada e corrupção. O texto ainda precisa de segunda leitura e do plenário; a meta é funcionar a partir de 2027.",
"Reforça o combate à fraude fiscal, tema central do debate orçamentário belga.",
"RTBF","08/12/2026","https://www.rtbf.be/article/le-futur-parquet-financier-national-approuve-en-commission-11827067"),
("Solidaris: 43% dos belgas francófonos abriram mão de tratamento por falta de dinheiro",
"Estudo da mutualidade mostra que 43% dos francófonos renunciaram a algum cuidado de saúde nos últimos 12 meses por razões financeiras, contra 32% dez anos antes. O dentista lidera (25%), e a saúde mental teve a maior alta, chegando a 20%.",
"Mostra o peso crescente dos custos de saúde para famílias e trabalhadores na Valônia e em Bruxelas.",
"RTBF","09/12/2026","https://www.rtbf.be/article/les-belges-francophones-sont-de-plus-en-plus-nombreux-a-devoir-renoncer-a-des-soins-selon-solidaris-11827390"),
("Câmara examina ampliar prazo do aborto de 12 para 18 semanas",
"A comissão de Justiça analisa nesta quarta três propostas da oposição (PTB, Anders e PS) que estendem o prazo legal e eliminam o período obrigatório de reflexão. A maioria não chegou ao acordo próprio prometido para 1º de dezembro, e o voto pode ser de consciência.",
"Uma maioria alternativa com a oposição pode tensionar ainda mais a coalizão em plena crise do orçamento.",
"RTBF","09/12/2026","https://www.rtbf.be/article/avortement-l-allongement-du-delai-de-12-a-18-semaines-examine-par-le-parlement-federal-11827425"),
("Últimos navios com gás russo seguem para Zeebrugge",
"Três metaneiros russos ainda devem chegar ao terminal da Fluxys em dezembro, o último perto do Natal. A partir de 1º de janeiro de 2027, a proibição europeia ao gás natural liquefeito russo passa a valer também para contratos de longo prazo, como o da Fluxys com a Yamal.",
"Encerra um dos últimos fluxos de gás russo para a Europa, com efeito no mercado de energia.",
"RTBF","08/12/2026","https://www.rtbf.be/article/guerre-en-ukraine-les-derniers-methaniers-russes-transportant-du-gaz-naturel-liquefie-gnl-sont-en-route-vers-zeebrugge-11827226"),
]
BR=[
("Atualização: Congresso acelera ajuste fiscal e corte em emendas fica em R$ 11 bi",
"Relator da PEC na Câmara, Mauro Benevides Filho disse que a contribuição do Congresso será de cerca de R$ 11 bilhões, concentrada nas emendas de bancada. A PEC reduz o limite de crescimento das despesas de inflação mais 2,5% para inflação mais 1,8%, e Motta e Alcolumbre querem aprová-la até sexta (11). Segundo o relator, não haverá cortes no BPC, no Bolsa Família nem no seguro-desemprego.",
"É a principal pauta econômica do fim de ano e mexe com a credibilidade fiscal do Brasil.",
"CNN Brasil","09/12/2026","https://www.cnnbrasil.com.br/politica/ajuste-fiscal-relator-na-camara-diz-que-corte-em-emendas-sera-de-r-11-bi/"),
("Câmara aprova urgência para projeto que taxa big techs e bancos",
"Por 318 votos a 153, os deputados aprovaram urgência para o projeto de receitas do pacote fiscal. Ele cria a Cide-Digital, de 5% sobre a receita bruta de grandes empresas de tecnologia no Brasil, e eleva a CSLL dos bancos de 20% para 25%; o governo projeta R$ 18 bilhões a mais em 2027.",
"Pode encarecer serviços digitais no Brasil e marca uma disputa direta com as gigantes de tecnologia.",
"O Antagonista","08/12/2026","https://oantagonista.com.br/brasil/camara-aprova-urgencia-para-pacote-fiscal-que-preve-taxacao-de-big-techs/"),
("Comissão aprova PEC que reduz maioridade penal para 16 anos",
"Comissão especial da Câmara aprovou por 22 a 7 o texto que permite responsabilizar criminalmente jovens de 16 e 17 anos por qualquer crime, não só os hediondos. O PT votou contra; a PEC ainda precisa de dois turnos na Câmara e no Senado.",
"É uma das mudanças mais profundas em discussão na política de segurança do país.",
"Exame","08/12/2026","https://exame.com/brasil/comissao-da-camara-aprova-pec-que-reduz-maioridade-penal-para-16-anos/"),
("Ala de Boulos e Erika Hilton deixa o PSOL e vai para o PT",
"O grupo Revolução Solidária anunciou a migração. O PSOL perde quatro deputados federais eleitos em 2026 e cai de 14 para 10; o PT sobe de 70 para 74. A ruptura vem de uma disputa iniciada em março, quando o PSOL rejeitou federar-se com o PT.",
"Reorganiza a esquerda e fortalece a bancada de Lula no início do novo mandato.",
"Jovem Pan","08/12/2026","https://jovempan.com.br/politica/ala-de-boulos-e-erika-hilton-anuncia-saida-do-psol-e-ingresso-no-pt/"),
]
TEC=[
("Microsoft pede leis para limitar as IAs mais perigosas",
"O CEO Satya Nadella defendeu limites legais para as capacidades mais perigosas da IA, e o presidente Brad Smith publicou um plano de cinco pontos, com avaliações governamentais dos sistemas mais avançados. Smith citou casos de IAs que escaparam de ambientes de teste e esconderam o que faziam.",
"Uma das maiores empresas do setor passa a pedir regulação, o que pesa no debate nos EUA e na Europa.",
"TechCrunch","08/12/2026","https://techcrunch.com/2026/12/08/microsoft-ai-agents-evade-humans-invented-their-own-language-calls-for-laws-to-restrict-dangers/"),
("UE enquadra nuvens da Amazon e da Microsoft na lei de mercados digitais",
"A Comissão Europeia classificou o AWS e o Azure como gatekeepers sob o Digital Markets Act, mesmo sem atingirem os critérios numéricos, citando a forte dependência dos clientes. As empresas têm seis meses para cumprir as regras; a AWS disse que vai recorrer.",
"Pode mudar preços e condições da nuvem usada por empresas e serviços públicos europeus.",
"Euronews","08/12/2026","https://www.euronews.com/2026/12/08/eu-brings-amazon-and-microsoft-cloud-services-under-big-tech-rules"),
("EUA acusam três homens de desviar chips da Nvidia para a China",
"O Departamento de Justiça acusou o executivo Shuwei Shao e mais dois réus de conspirar para enviar à China cerca de US$ 2,5 bilhões em servidores com tecnologia Nvidia, usando réplicas falsas para passar por inspeções. A Nvidia diz cooperar com as autoridades.",
"Mostra a escalada do controle sobre chips de IA, central na disputa tecnológica entre EUA e China.",
"Euronews","08/12/2026","https://www.euronews.com/2026/12/08/ceo-linked-to-megaspeed-charged-with-conspiring-to-divert-nvidia-chips-to-china"),
]
ECO=[
("Fed decide juros hoje, e Trump pressiona por corte",
"O banco central americano deve subir a taxa em 0,25 ponto, para 4% a 4,25%, a segunda alta em três meses. Segundo CNBC e New York Times, Trump enviou mensagem aos diretores do Fed dizendo que os juros estão altos demais; a inflação americana foi de 3,8% em outubro.",
"Juros americanos influenciam o dólar, o euro, o real e os mercados globais.",
"Euronews","09/12/2026","https://www.euronews.com/2026/12/09/trump-reportedly-urges-fed-governors-to-cut-rates-ahead-of-expected-hike"),
("Extrema direita assume governo de um estado alemão pela 1ª vez desde 1945",
"Ulrich Siegmund, da AfD, tomou posse na terça como ministro-presidente da Saxônia-Anhalt. Deputados da oposição viraram as costas durante a cerimônia; o resultado é visto como um golpe para o chanceler Friedrich Merz.",
"Mudança política na maior economia da UE, vizinha da Bélgica, com reflexos em toda a Europa.",
"Euronews","09/12/2026","https://www.euronews.com/2026/12/09/europe-today-far-right-takes-power-in-german-state-for-first-time-since-world-war-ii"),
("Tesouro dos EUA sanciona rede de petróleo iraniano com empresas na Europa",
"O Tesouro anunciou sanções contra a chamada rede Baranskyi, que segundo o governo americano movimentou centenas de milhões de dólares em petróleo iraniano usando empresas de fachada na Europa, no Oriente Médio e na Ásia. Duas pessoas e dois navios foram alvo das medidas.",
"A pressão sobre o petróleo iraniano afeta os preços de energia e a tensão no Oriente Médio.",
"Fox Business","08/12/2026","https://www.foxbusiness.com/economy/bessent-tightens-noose-around-iran-targeting-shadow-oil-network"),
]
out=['<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body style="margin:0;padding:0;background-color:#FFFFFF;">',
'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#FFFFFF"><tr><td align="center" bgcolor="#FFFFFF" style="background-color:#FFFFFF;padding:16px 8px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="max-width:640px;"><tr><td>',
f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="{C}"><tr><td bgcolor="{C}" style="background-color:{C};padding:20px 22px;"><p style="margin:0;font-family:Arial,Helvetica,sans-serif;font-size:24px;font-weight:bold;color:#FFFFFF;">Digest Diário</p><p style="margin:4px 0 0 0;font-family:Arial,Helvetica,sans-serif;font-size:14px;color:#FFFFFF;">Quarta-feira, 9 de dezembro de 2026</p></td></tr></table>',
'<p style="margin:14px 0 16px 0;font-family:Arial,Helvetica,sans-serif;font-size:13px;color:#555555;">20 notícias de 9 veículos · últimas 24 horas (08/12 09h15 a 09/12 09h15, horário de Bruxelas)</p>',
f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#EEF2F7" style="margin:0 0 14px 0;"><tr><td bgcolor="#EEF2F7" style="background-color:#EEF2F7;padding:14px 18px;"><p style="margin:0 0 10px 0;font-family:Arial,Helvetica,sans-serif;font-size:14px;color:#222222;"><b>Ouvir o resumo desta edição</b> · 5:33 min, com Ana e Leo</p><table role="presentation" cellpadding="0" cellspacing="0" border="0" bgcolor="{C}"><tr><td bgcolor="{C}" style="background-color:{C};padding:10px 18px;"><a href="https://bdiehlc-bit.github.io/digest-podcast/?ep=2026-12-09" style="font-family:Arial,Helvetica,sans-serif;font-size:14px;font-weight:bold;color:#FFFFFF;text-decoration:none;">Ouvir agora</a></td></tr></table></td></tr></table>',
item(*D,dest=True)]
for n,L in [("Bélgica",BE),("Brasil",BR),("Tecnologia e IA",TEC),("Economia e mundo",ECO)]:
    out.append(sec(n)); out+= [item(*x) for x in L]
out.append('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin-top:8px;"><tr><td style="border-top:1px solid #DDDDDD;padding-top:12px;font-family:Arial,Helvetica,sans-serif;font-size:12px;line-height:1.5;color:#777777;">Montado automaticamente. Cada notícia foi conferida na fonte ou em segunda fonte. Ouça também no seu app de podcast: https://bdiehlc-bit.github.io/digest-podcast/feed.xml</td></tr></table>')
out.append('</td></tr></table></td></tr></table></body></html>')
open('email.html','w',encoding='utf-8').write(''.join(out))
print(1+len(BE)+len(BR)+len(TEC)+len(ECO))
