import html, json
E=lambda s: html.escape(s, quote=True)
D="12/12/2026"; Y="11/12/2026"
destaque=("Orçamento belga: quarto dia de conclave termina sem acordo e sem nova reunião marcada",
"Bart De Wever e os presidentes dos cinco partidos da coalizão Arizona ficaram mais de dez horas reunidos e saíram pouco antes das 2h deste sábado sem acordo; segundo a RTBF, MR e Vooruit rejeitaram o novo quadro apresentado pelo premiê. O clima foi esfriado pelo caso da ministra da Justiça, Annelies Verlinden, cuja moção de apoio não teve o voto do presidente do MR. Segundo fontes da Belga, nada está agendado por enquanto. Atualização do impasse noticiado nas edições anteriores.",
"É desse acordo que dependem os próximos cortes, impostos e reformas que afetam salários, aposentadorias e serviços de quem mora na Bélgica; sem ele, o governo federal entra em crise.",
"La Libre (Belga)", D, "https://www.lalibre.be/belgique/politique-belge/2026/12/12/crise-gouvernementale-la-quatrieme-journee-de-conclave-sest-achevee-sans-accord-4GJP62P2AJENZKM3V5M3QWHQEE/")
secoes=[("Bélgica",[
("Patrões pedem ao governo que feche o acordo nuclear com a Engie",
"Em carta aberta, as federações patronais VBO/FEB, Voka e Beci, com empresários e acadêmicos, pedem um acordo equilibrado com a Engie para que o Estado assuma os sete reatores de Doel e Tihange, preserve ao máximo a capacidade existente e prepare novas centrais.",
"O futuro do nuclear pesa na conta de luz e na segurança do abastecimento nos próximos invernos.",
"VRT NWS", D, "https://www.vrt.be/vrtnws/nl/2026/12/12/werkgevers-sporen-regering-aan-tot-akkoord-met-engie-over-overna/"),
("Estoques de gás da Bélgica estão excepcionalmente baixos",
"Segundo dados da Gas Infrastructure Europe analisados pelo L'Echo, os estoques belgas estavam em 58,9% da capacidade em 10 de dezembro, contra média de 81,4% nessa data entre 2019 e 2025. Na Europa, o nível (58,8%) é o menor já registrado.",
"Estoques baixos em pleno inverno aumentam o risco de alta no preço do gás e do aquecimento.",
"La Libre (Belga)", D, "https://www.lalibre.be/economie/conjoncture/2026/12/12/un-chiffre-alarmant-les-stocks-de-gaz-en-belgique-a-un-niveau-exceptionnellement-bas-HCHSRJRFPJCSLNQJEA6STNK6CQ/"),
("Fisco terá dados de faturas quase em tempo real a partir de 2028",
"O e-reporting, aprovado pela Câmara em 3 de dezembro, obrigará empresas sujeitas ao IVA belga a informar ao fisco, via rede Peppol, as faturas eletrônicas emitidas e recebidas a partir de janeiro de 2028. O decreto real com os prazos é esperado no início de 2027; o governo mira cerca de meio bilhão de euros por ano até 2029.",
"Quem tem empresa ou atua como independente na Bélgica precisa preparar a contabilidade para a nova obrigação.",
"La Libre", Y, "https://www.lalibre.be/economie/mes-finances/2026/12/11/le-fisc-disposera-de-vos-informations-quasiment-en-temps-reel-KPO2YTLUKFD3TMGVHNQKABUGLA/"),
("Ensino superior francófono pode trocar o decreto Paysage pelo decreto Parcours",
"A ministra Elisabeth Degryse (Les Engagés) discute uma reforma que dividiria o ano em cinco bimestres, com avaliação contínua, fim da segunda sessão de agosto e um teste de competências no início do primeiro ano. O texto ainda não passou em primeira leitura no governo da Federação Valônia-Bruxelas.",
"Muda o calendário e a avaliação nas universidades e faculdades da Valônia e de Bruxelas, inclusive para quem tem filhos perto de entrar no ensino superior.",
"RTBF", Y, "https://www.rtbf.be/article/fini-le-decret-paysage-voici-le-decret-parcours-quelles-sont-les-pistes-de-cette-nouvelle-reforme-de-l-enseignement-superieur-11828759"),
("Patrimônio imobiliário das famílias belgas passa de 2 trilhões de euros",
"Pela primeira vez, o valor total dos imóveis dos particulares superou essa marca em 2025, chegando a 2.056 bilhões de euros (+4%), segundo números divulgados pelo Banco Nacional da Bélgica. O total já supera os ativos financeiros das famílias, de 1.724 bilhões.",
"Mostra o peso dos imóveis na riqueza das famílias, tema central nos debates sobre impostos no orçamento.",
"RTBF (com Belga)", Y, "https://www.rtbf.be/article/plus-de-2000-milliards-d-euros-c-est-la-valeur-du-patrimoine-immobilier-total-des-particuliers-belges-et-c-est-une-premiere-11828778"),
]),("Brasil",[
("Congresso promulga emenda do ajuste fiscal e libera doação de empresas a campanhas",
"A Emenda Constitucional 143/2026 limita o crescimento real dos gastos a 1,8% ao ano quando a dívida sobe, corta emendas parlamentares em 10% e o fundo eleitoral em 30%; o Planejamento estima contenção de R$ 70 bilhões. A Câmara retirou o teto constitucional para doações de empresas, que passarão a ser reguladas por lei.",
"Define o aperto fiscal do novo mandato de Lula e muda o financiamento das próximas campanhas.",
"Exame", Y, "https://exame.com/brasil/congresso-promulga-pec-do-ajuste-fiscal-que-preve-economia-de-r-70-bi-ao-ano/"),
("Lula convida Kassab para Cidades e Domingos Neto para Agricultura",
"Segundo a CNN Brasil, Lula fez o convite formal ao presidente do PSD, Gilberto Kassab, para o Ministério das Cidades e ao deputado Domingos Neto (PSD-CE) para a Agricultura. A fatia do Republicanos no quarto mandato seria comunicada ao partido neste sábado.",
"Mostra como o centrão entra na Esplanada e o desenho de forças do novo governo.",
"CNN Brasil", Y, "https://www.cnnbrasil.com.br/blogs/taina-falcao/politica/lula-convida-kassab-para-cidades-e-domingos-neto-para-agricultura/"),
("PGR pede ao STF mais prazo para a primeira fase da escala 5x2",
"O procurador-geral Paulo Gonet considera curto o prazo para a jornada semanal cair de 44 para 42 horas em 16 de dezembro e pede que o STF fixe nova data. O plenário virtual do Supremo julga o tema de segunda (14) até terça (15).",
"A decisão define se a redução da jornada começa já na próxima semana para milhões de trabalhadores.",
"O Antagonista", Y, "https://oantagonista.com.br/brasil/pgr-pede-ao-stf-novo-prazo-para-inicio-da-escala-5x2/"),
("Salário mínimo de 2027 será de R$ 1.743",
"Com o INPC de 4,89% em 12 meses até novembro e ganho real de 2,5%, o mínimo sobe R$ 122 (7,53%) sobre os R$ 1.621 atuais. O novo valor vale a partir de 1º de janeiro e reajusta também benefícios do INSS e o BPC.",
"Referência para salários, aposentadorias e benefícios sociais no Brasil em 2027.",
"Exame", Y, "https://exame.com/brasil/salario-minimo-em-2027-tera-alta-de-r-122-com-inpc-de-novembro-entenda-o-valor/"),
("Decreto restringe dados do governo federal em nuvens externas",
"O Decreto 13.201 cria uma política de governança de dados e só permite hospedar informações federais em infraestrutura externa, inclusive estrangeira, se não forem dados restritos, houver análise de risco à soberania e cópia de segurança no Brasil. Vale para contratos firmados 180 dias após a publicação.",
"Afeta Amazon, Microsoft, Google e outros provedores que vendem nuvem ao governo brasileiro.",
"Exame", Y, "https://exame.com/brasil/governo-restringe-hospedagem-de-dados-publicos-em-nuvens-externas/"),
]),("Tecnologia e IA",[
("Pesquisador diz ter invadido sistemas de imigração de seis países",
"O pesquisador americano Eaton Zveare afirma ter acessado sistemas de Nigéria, Etiópia, Fiji, Sri Lanka, Zâmbia e Gana e divulgou imagens que seriam de passaportes do príncipe Harry, Meghan Markle, Bill Gates e Boris Johnson. A AFP não conseguiu verificar; o governo britânico diz investigar com urgência.",
"Expõe a fragilidade de sistemas de vistos e passaportes que guardam dados sensíveis de viajantes.",
"Euronews (AFP)", Y, "https://www.euronews.com/2026/12/11/hacker-claims-to-have-breached-immigration-systems-in-six-countries"),
("Estudo vê mais de 50% de chance de IA superar os melhores humanos até 2028",
"Cinco economistas da Anthropic e um pesquisador de Stanford estimam uma chance \"melhor que meio a meio\" de a IA ficar muito mais capaz que os melhores humanos na maioria das tarefas cognitivas até o fim de 2028, puxada pela autoaprimoração dos sistemas. Os autores admitem grande incerteza.",
"Alimenta o debate sobre regulação de IA e o impacto no trabalho qualificado.",
"Euronews Next", Y, "https://www.euronews.com/2026/12/11/ai-could-become-vastly-more-capable-than-humans-by-2028-study-warns"),
("Jensen Huang sai de audiência no Congresso sem convencer deputados",
"O CEO da Nvidia depôs em sessão fechada na Comissão de Inteligência da Câmara dos EUA sobre o desvio de chips para a China. Deputados republicanos saíram ainda preocupados e, segundo o Wall Street Journal, a apuração está se ampliando para a gestão dos controles de exportação.",
"A Nvidia é o termômetro do setor de IA, e o caso pesa sobre as ações de tecnologia.",
"TechCrunch", Y, "https://techcrunch.com/2026/12/11/jensen-huang-had-another-bad-day-in-congress/"),
]),("Economia e mundo",[
("Trump diz que Putin aceitou duas tréguas curtas na Ucrânia",
"Segundo Trump, haverá cessar-fogo de 31 de dezembro a 2 de janeiro e de 6 a 8 de janeiro, além de uma troca de 3.404 prisioneiros. No mesmo dia, ataques russos a transportes públicos em Zaporíjia mataram pelo menos 25 civis, e uma explosão em Kiev matou quatro pessoas, entre elas um general.",
"A guerra define a segurança e o custo de energia na Europa.",
"La Libre (AFP)", Y, "https://www.lalibre.be/dernieres-depeches/2026/12/11/ukraine-25-morts-dans-des-frappes-russes-a-zaporijjia-quatre-dans-un-attentat-a-kiev-K7BLYPT7WJBGFERIGKTEMBLRRM/"),
("Senado dos EUA aprova lei provisória e evita paralisação do governo",
"Horas antes do prazo da meia-noite, o Senado aprovou uma resolução que financia o governo federal até 19 de março e a enviou a Trump. O texto deixou de fora os 12,5 bilhões de dólares para modernizar o controle de tráfego aéreo.",
"Evita um apagão de serviços na maior economia do mundo às vésperas das festas.",
"Fox News", Y, "https://www.foxnews.com/politics/senate-blasts-through-infighting-assist-from-trump-halt-shutdown"),
("AIE prevê demanda de petróleo ainda abaixo de 2025 no ano que vem",
"No relatório mensal, a Agência Internacional de Energia projeta demanda de 104,4 milhões de barris por dia em 2027, ainda abaixo do nível de 2025, e um excedente de 2,5 milhões de barris por dia. O Brent caiu quase 5%, para cerca de 86 dólares.",
"Petróleo mais barato tende a aliviar combustíveis e inflação na Europa.",
"Euronews Business", Y, "https://www.euronews.com/2026/12/11/global-oil-demand-to-stay-well-below-2025-levels-in-2027-iea-says"),
("Von der Leyen e Costa se reúnem com Xi Jinping no G20 de Miami",
"A Comissão Europeia anunciou o encontro para domingo, à margem do G20, dias depois de Bruxelas lançar medidas para reduzir a dependência da China. A UE tem déficit comercial recorde de 1 bilhão de euros por dia com o país e quer prorrogar a trégua das terras raras, que vai até 10 de janeiro.",
"As relações comerciais com a China afetam preços, empregos industriais e a transição energética na Europa.",
"Euronews Business", Y, "https://www.euronews.com/2026/12/11/von-der-leyen-and-costa-to-meet-xi-in-miami-amid-trade-tensions-between-brussels-and-beiji"),
("UE vai elevar impostos sobre tabaco e taxar vape e sachês de nicotina",
"Os ministros de Finanças dos 27 aprovaram por unanimidade a revisão dos impostos mínimos, a primeira desde 2011. O líquido de vape com nicotina terá imposto mínimo de 30% do preço médio ou 36 centavos por ml; as novas taxas entram aos poucos a partir de 2028, e a cota trazida de outro país da UE cai de 800 para 200 cigarros.",
"Encarece cigarro e vape na Bélgica nos próximos anos e muda o que se pode trazer de viagem.",
"La Libre (dépêche)", Y, "https://www.lalibre.be/dernieres-depeches/2026/12/11/lue-va-taxer-le-vapotage-et-les-sachets-de-nicotine-au-nom-de-la-sante-publique-54PHBTH46RBPHJEGA4PA2GL5Q4/"),
])]
F="font-family:Arial,Helvetica,sans-serif;"
def body(t,r,w,v,d,l,dest=False):
    s=f'<p style="margin:0 0 6px 0;{F}font-size:17px;line-height:1.35;font-weight:bold;color:#1F3A5F;"><a href="{E(l)}" style="color:#1F3A5F;text-decoration:none;">{E(t)}</a></p><p style="margin:0 0 8px 0;{F}font-size:14px;line-height:1.6;color:#222222;">{E(r)}</p><p style="margin:0 0 8px 0;{F}font-size:14px;line-height:1.6;color:#222222;"><b>Por que importa:</b> {E(w)}</p><p style="margin:0;{F}font-size:12px;line-height:1.5;color:#666666;">{E(v)} · {d} · <a href="{E(l)}" style="color:#1F3A5F;">Ler a matéria</a></p>'
    return s
n=1+sum(len(x[1]) for x in secoes)
out=['<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body style="margin:0;padding:0;background-color:#FFFFFF;">',
'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#FFFFFF"><tr><td align="center" bgcolor="#FFFFFF" style="background-color:#FFFFFF;padding:16px 8px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="max-width:640px;"><tr><td>',
f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#1F3A5F"><tr><td bgcolor="#1F3A5F" style="background-color:#1F3A5F;padding:20px 22px;"><p style="margin:0;{F}font-size:24px;font-weight:bold;color:#FFFFFF;">Digest Diário</p><p style="margin:4px 0 0 0;{F}font-size:14px;color:#FFFFFF;">Sábado, 12 de dezembro de 2026</p></td></tr></table>',
f'<p style="margin:14px 0 16px 0;{F}font-size:13px;color:#555555;">{n} notícias de 9 veículos · últimas 24 horas (11/12 09:16 a 12/12 09:16, horário de Bruxelas)</p>',
f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#EEF2F7" style="margin:0 0 14px 0;"><tr><td bgcolor="#EEF2F7" style="background-color:#EEF2F7;padding:14px 18px;"><p style="margin:0 0 10px 0;{F}font-size:14px;color:#222222;"><b>Ouvir o resumo desta edição</b> · 5:08 min, com Ana e Leo</p><table role="presentation" cellpadding="0" cellspacing="0" border="0" bgcolor="#1F3A5F"><tr><td bgcolor="#1F3A5F" style="background-color:#1F3A5F;padding:10px 18px;"><a href="https://bdiehlc-bit.github.io/digest-podcast/?ep=2026-12-12" style="{F}font-size:14px;font-weight:bold;color:#FFFFFF;text-decoration:none;">Ouvir agora</a></td></tr></table></td></tr></table>',
f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#EEF2F7" style="margin:0 0 14px 0;"><tr><td bgcolor="#EEF2F7" style="background-color:#EEF2F7;border-left:4px solid #1F3A5F;padding:16px 18px;"><p style="margin:0 0 6px 0;{F}font-size:11px;font-weight:bold;letter-spacing:1px;color:#1F3A5F;text-transform:uppercase;">Destaque</p>'+body(*destaque)+'</td></tr></table>']
for nome,items in secoes:
    out.append(f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:10px 0 10px 0;"><tr><td style="border-top:2px solid #1F3A5F;padding-top:10px;{F}font-size:13px;font-weight:bold;letter-spacing:1px;text-transform:uppercase;color:#1F3A5F;">{E(nome)}</td></tr></table>')
    for it in items:
        out.append('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#FFFFFF" style="margin:0 0 14px 0;"><tr><td bgcolor="#FFFFFF" style="background-color:#FFFFFF;padding:16px 18px;">'+body(*it)+'</td></tr></table>')
out.append(f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin-top:8px;"><tr><td style="border-top:1px solid #DDDDDD;padding-top:12px;{F}font-size:12px;line-height:1.5;color:#777777;">Montado automaticamente. Cada notícia foi conferida na fonte ou em segunda fonte. Ouça também no seu app de podcast: https://bdiehlc-bit.github.io/digest-podcast/feed.xml</td></tr></table>')
out.append('</td></tr></table></td></tr></table></body></html>')
open('/home/user/digest-podcast/podcast/email.html','w',encoding='utf-8').write(''.join(out))
print(n, len(''.join(out)))
