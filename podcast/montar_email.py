import html
C="#1F3A5F"
def a(s): return html.escape(s, quote=True)
def card(n, destaque=False):
    t,res,pq,veic,data,link=n
    if destaque:
        return f'''<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#EEF2F7" style="margin:0 0 14px 0;"><tr><td bgcolor="#EEF2F7" style="background-color:#EEF2F7;border-left:4px solid {C};padding:16px 18px;"><p style="margin:0 0 6px 0;font-family:Arial,Helvetica,sans-serif;font-size:11px;font-weight:bold;letter-spacing:1px;color:{C};text-transform:uppercase;">Destaque</p><p style="margin:0 0 6px 0;font-family:Arial,Helvetica,sans-serif;font-size:17px;line-height:1.35;font-weight:bold;color:{C};"><a href="{a(link)}" style="color:{C};text-decoration:none;">{a(t)}</a></p><p style="margin:0 0 8px 0;font-family:Arial,Helvetica,sans-serif;font-size:14px;line-height:1.6;color:#222222;">{a(res)}</p><p style="margin:0 0 8px 0;font-family:Arial,Helvetica,sans-serif;font-size:14px;line-height:1.6;color:#222222;"><b>Por que importa:</b> {a(pq)}</p><p style="margin:0;font-family:Arial,Helvetica,sans-serif;font-size:12px;line-height:1.5;color:#666666;">{a(veic)} · {data} · <a href="{a(link)}" style="color:{C};">Ler a matéria</a></p></td></tr></table>'''
    return f'''<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#FFFFFF" style="margin:0 0 14px 0;"><tr><td bgcolor="#FFFFFF" style="background-color:#FFFFFF;padding:16px 18px;"><p style="margin:0 0 6px 0;font-family:Arial,Helvetica,sans-serif;font-size:17px;line-height:1.35;font-weight:bold;color:{C};"><a href="{a(link)}" style="color:{C};text-decoration:none;">{a(t)}</a></p><p style="margin:0 0 8px 0;font-family:Arial,Helvetica,sans-serif;font-size:14px;line-height:1.6;color:#222222;">{a(res)}</p><p style="margin:0 0 8px 0;font-family:Arial,Helvetica,sans-serif;font-size:14px;line-height:1.6;color:#222222;"><b>Por que importa:</b> {a(pq)}</p><p style="margin:0;font-family:Arial,Helvetica,sans-serif;font-size:12px;line-height:1.5;color:#666666;">{a(veic)} · {data} · <a href="{a(link)}" style="color:{C};">Ler a matéria</a></p></td></tr></table>'''
def sec(nome):
    return f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:10px 0 10px 0;"><tr><td style="border-top:2px solid {C};padding-top:10px;font-family:Arial,Helvetica,sans-serif;font-size:13px;font-weight:bold;letter-spacing:1px;text-transform:uppercase;color:{C};">{nome}</td></tr></table>'

D=("Atualização: N-VA descarta dissolver a Câmara e abre caminho para um “De Wever II”",
 "Um dia depois de o rei aceitar a demissão do governo De Wever (sábado, 12/12), o líder da bancada do N-VA, Axel Ronse, disse no domingo que o partido não apoiará uma moção de dissolução na terça-feira. Sem dissolução por maioria absoluta, não há eleição antecipada por ora; o presidente da Câmara, Peter De Roover (N-VA), defendeu retomar as negociações para evitar novo atraso.",
 "Decide se a Bélgica vai às urnas em cerca de 40 dias ou se a coalizão Arizona tenta renascer — com pensões, desemprego, impostos e o orçamento federal em jogo.",
 "La Libre","13/12/2026","https://www.lalibre.be/belgique/politique-belge/2026/12/13/chute-du-gouvernement-la-n-va-ne-soutiendra-pas-une-motion-de-dissolution-mardi-W7UU4SKWFRD4BKZS77XPMVN3II/")
BE=[
("Atualização: o que fica travado com o governo em assuntos correntes",
 "Segundo a RTBF, ficam em suspenso a negociação com a Engie sobre o nuclear belga (carta de intenções válida até 30 de junho de 2027), a compra de mais onze F-35, a ampliação do prazo do aborto e a compensação federal a prefeituras e CPAS. A partir de 1º de janeiro, o gasto federal segue duodécimos provisórios com base no orçamento de 2026.",
 "Mostra que decisões com efeito no bolso e nos serviços públicos ficam paradas enquanto não houver governo pleno.",
 "RTBF","13/12/2026","https://www.rtbf.be/article/nucleaire-ivg-f-35-les-dossiers-politiques-compromis-par-la-chute-du-gouvernement-de-wever-11829456"),
("Queda do governo federal pesa sobre as prefeituras",
 "A RTBF ouviu prefeitos valões: o reforço prometido aos CPAS para absorver excluídos do seguro-desemprego segue sem valor definido, e em Chimay, Beaumont, Froidchapelle e Charleroi mais de 6 em cada 10 excluídos já pediram ajuda. Uma eleição antecipada também teria custo para os municípios — em Gerpinnes, bem acima de 100.000 euros.",
 "Os serviços locais (CPAS, polícia, organização de eleições) que atendem quem mora na Valônia dependem dessas verbas.",
 "RTBF","13/12/2026","https://www.rtbf.be/article/fusions-volontaires-des-zones-de-police-financement-complementaire-des-cpas-organisation-d-elections-l-absence-d-un-gouvernement-federal-a-des-consequences-sur-les-communes-11829602"),
("Atualização: Liège e Charleroi mantêm orçamentos de 2027 no vermelho",
 "Os prefeitos Willy Demeyer (Liège) e Thomas Dermine (Charleroi) defendem orçamentos desequilibrados e culpam a Região e o governo federal por compromissos não cumpridos, como o fim do plano Oxygène em 2026. Segundo La Libre, o ministro valão François Desquesnes deve rejeitá-los e pôr as cidades em duodécimos provisórios.",
 "Sinal da pressão financeira sobre as grandes cidades valãs, que pode atrasar investimentos e projetos de mobilidade.",
 "La Libre","14/12/2026","https://www.lalibre.be/belgique/politique-belge/2026/12/14/le-bourgmestre-de-liege-ne-veut-pas-faire-des-economies-supplementaires-dans-la-douleur-et-linjustice-QULQNFH7CZBOZAFIPQKNDKL6VU/"),
("Pieter De Crem, ex-CD&V, lança o partido De Conservatieven",
 "O ex-ministro da Defesa e do Interior anunciou um partido conservador e economicamente de direita, focado em migração, segurança e economia. Ele afirma que o cordão sanitário contra o Vlaams Belang não vale para a nova legenda; ainda não se sabe onde disputará eleições.",
 "Um novo ator na direita flamenga pode mexer no tabuleiro caso a crise termine em eleições antecipadas.",
 "VRT NWS","13/12/2026","https://www.vrt.be/vrtnws/nl/2026/12/13/pieter-de-crem-nieuwe-partij-de-conservatieven/"),
]
BR=[
("Atualização: Dino vota para manter a escala 5x2 a partir de quarta (16)",
 "O ministro Flávio Dino defendeu manter o início da transição em 16 de dezembro, com a jornada caindo de 44 para 42 horas semanais sem redução de salário, contrariando o pedido de adiamento da PGR. O plenário virtual extraordinário do STF julga de segunda (14), às 9h, até terça (15), às 23h59; se não concluir, vale a liminar de Dino.",
 "Muda a rotina de trabalho de milhões de brasileiros já nesta semana.",
 "CNN Brasil","13/12/2026","https://www.cnnbrasil.com.br/politica/dino-antecipa-voto-e-defende-manter-inicio-da-5x2-no-dia-16-de-dezembro/"),
("Nunes Marques vota contra recurso de Bolsonaro sobre inelegibilidade",
 "Segundo O Antagonista, o presidente do TSE e relator, Kassio Nunes Marques, votou para rejeitar o recurso que tenta levar ao STF a condenação de 2023 que deixou Jair Bolsonaro inelegível por oito anos. O julgamento virtual começou em 11/12, e os demais ministros têm até quinta (17) para votar.",
 "Mantém fechado, por ora, o caminho de Bolsonaro para rever a inelegibilidade no Supremo.",
 "O Antagonista","13/12/2026","https://oantagonista.com.br/brasil/nunes-marques-rejeita-recurso-de-bolsonaro-contra-inelegibilidade/"),
("PF passa a exigir conta individual no gov.br para tirar passaporte",
 "Desde 14 de dezembro, com o novo formulário no portal da PF, todo solicitante — inclusive crianças e adolescentes — precisa de conta gov.br própria, nível bronze ou superior. A matéria trata de pedidos feitos no Brasil e não diz se a regra vale nos consulados.",
 "Quem pretende renovar o passaporte, seu ou dos filhos, numa viagem ao Brasil precisa criar as contas antes.",
 "Exame","13/12/2026","https://exame.com/brasil/pf-passa-a-exigir-conta-individual-no-gov-br-para-emissao-de-passaporte/"),
("Lula vai ao G20 em Miami com encontros com Xi, Sheinbaum e Carney",
 "A cúpula acontece nesta segunda e terça. Lula terá bilateral com Xi Jinping e reunião a três com México e Canadá; não há bilateral formal com Trump. Brasil e EUA divergem sobre energia e tarifas, o que pode impedir uma declaração final conjunta.",
 "Define o tom da relação do Brasil com EUA e China antes da posse do novo mandato.",
 "Exame","13/12/2026","https://exame.com/brasil/lula-embarca-para-o-g20-e-busca-dialogo-com-trump-xi-jinping-e-putin/"),
("Michelle rebate Flávio Bolsonaro e expõe racha no PL",
 "Depois de Flávio dizer que ela não é tão “jairzista” por não apoiar Rogério Marinho na disputa pela presidência do Senado, Michelle respondeu que sua aliança é com o marido. O PL vive disputa interna, e Valdemar Costa Neto foi aos EUA discutir a reorganização do partido.",
 "A divisão na família Bolsonaro e no PL redesenha a oposição para o próximo ciclo.",
 "CNN Brasil","13/12/2026","https://www.cnnbrasil.com.br/politica/michelle-rebate-criticas-de-flavio-e-diz-que-alianca-e-com-jair-bolsonaro/"),
]
TE=[
("Pane global derruba Instagram, WhatsApp e Facebook",
 "Os relatos de falha dispararam por volta das 5h43 (horário da Europa Central) desta segunda, atingindo também Messenger e o assistente Muse; na primeira meia hora, mais de 34.630 usuários reportaram problemas no Instagram nos EUA. Até a publicação, a Meta não havia explicado a causa.",
 "Se o WhatsApp falhou hoje cedo, não foi só com você — e pode afetar contatos com família e trabalho.",
 "Euronews","14/12/2026","https://www.euronews.com/2026/12/14/instagram-whatsapp-facebook-down-in-major-global-meta-outage"),
("Jogos como Tetris atrapalham agentes de IA usados em ciberataques",
 "A empresa de segurança Tracebit plantou jogos clássicos num ambiente AWS de teste; os agentes ofensivos se distraíram, cumpriram 21% menos objetivos e levaram 2,7 vezes mais tempo, em média.",
 "Aponta uma defesa barata e inesperada contra ataques automatizados por IA, que crescem também na Europa.",
 "TechCrunch","13/12/2026","https://techcrunch.com/2026/12/13/researchers-found-that-video-games-like-tetris-can-hinder-ai-cyberattacks/"),
("Europa quer mobilizar 10 bilhões de euros para autonomia espacial",
 "A ESA vai redirecionar €263 milhões liberados pela redução do programa Lunar Gateway, da NASA, para astronautas europeus na Lua, missões robóticas e um sistema próprio de transporte de tripulação, com meta de mobilizar €10 bilhões em dez anos.",
 "Mostra a Europa buscando autonomia em relação aos EUA num setor estratégico.",
 "Euronews","13/12/2026","https://www.euronews.com/2026/12/13/europe-plans-10-billion-programme-for-autonomous-lunar-and-space-capacity"),
]
EM=[
("Putin diz estar pronto para guerra se a Europa atacar e põe míssil Sarmat em serviço",
 "Às vésperas do G20 em Miami, do qual participa por vídeo, Putin afirmou que o míssil Sarmat, apelidado de “Satan 2”, entrou em “serviço de combate”, e que a Rússia repeliria um ataque europeu.",
 "Eleva a tensão com a Europa justamente quando os líderes discutem segurança e a guerra na Ucrânia.",
 "Fox News","13/12/2026","https://www.foxnews.com/world/putin-warns-europe-touts-satan-2-nuclear-missile-combat-duty-leaders-arrive-g20"),
("Novo chanceler de Israel retoma presença diplomática na Irlanda e na Espanha",
 "Yair Lapid assumiu a chancelaria israelense falando na “maior crise diplomática” do país e anunciou a volta do embaixador à Espanha e a reabertura da embaixada em Dublin, encerrando a política de boicote adotada após o reconhecimento da Palestina por esses países.",
 "Sinaliza degelo entre Israel e a União Europeia após anos de atrito.",
 "VRT NWS","13/12/2026","https://www.vrt.be/vrtnws/nl/2026/12/13/israel-diplomatieke-aanwezigheid-ierland-spanje-yair-lapid/"),
("BP vende negócio no Mar do Norte à Serica Energy por até US$ 3,6 bilhões",
 "O pagamento base é de cerca de US$ 2,45 bilhões, e até US$ 1,15 bilhão depende de metas de produção. A conclusão está prevista para o fim de 2027, sujeita a aprovação regulatória.",
 "Mostra grandes petroleiras europeias se desfazendo de ativos no Mar do Norte.",
 "Euronews","14/12/2026","https://www.euronews.com/2026/12/14/bp-agrees-to-sell-north-sea-business-to-serica-energy-for-up-to-334bn"),
("Bancos dos EUA tentam barrar teto de juros do cartão de crédito",
 "Democratas no Congresso e a Casa Branca discutem um limite ao menos temporário, de 10%, para os juros do cartão; a taxa mediana hoje é de cerca de 22,2%. Os bancos dizem que o teto reduziria o acesso ao crédito.",
 "Mexeria com o lucro dos grandes bancos americanos e com o crédito na maior economia do mundo.",
 "Euronews","14/12/2026","https://www.euronews.com/2026/12/14/banks-scramble-to-block-credit-card-rate-cap-as-washington-eyes-crackdown"),
]
n=1+len(BE)+len(BR)+len(TE)+len(EM)
veics={x[3] for x in [D]+BE+BR+TE+EM}
pod=f'''<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#EEF2F7" style="margin:0 0 14px 0;"><tr><td bgcolor="#EEF2F7" style="background-color:#EEF2F7;padding:14px 18px;"><p style="margin:0 0 10px 0;font-family:Arial,Helvetica,sans-serif;font-size:14px;color:#222222;"><b>Ouvir o resumo desta edição</b> · 4:57 min, com Ana e Leo</p><table role="presentation" cellpadding="0" cellspacing="0" border="0" bgcolor="{C}"><tr><td bgcolor="{C}" style="background-color:{C};padding:10px 18px;"><a href="https://bdiehlc-bit.github.io/digest-podcast/?ep=2026-12-14" style="font-family:Arial,Helvetica,sans-serif;font-size:14px;font-weight:bold;color:#FFFFFF;text-decoration:none;">Ouvir agora</a></td></tr></table></td></tr></table>'''
body=f'''<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body style="margin:0;padding:0;background-color:#FFFFFF;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#FFFFFF"><tr><td align="center" bgcolor="#FFFFFF" style="background-color:#FFFFFF;padding:16px 8px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="max-width:640px;"><tr><td>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="{C}"><tr><td bgcolor="{C}" style="background-color:{C};padding:20px 22px;"><p style="margin:0;font-family:Arial,Helvetica,sans-serif;font-size:24px;font-weight:bold;color:#FFFFFF;">Digest Diário</p><p style="margin:4px 0 0 0;font-family:Arial,Helvetica,sans-serif;font-size:14px;color:#FFFFFF;">Segunda-feira, 14 de dezembro de 2026</p></td></tr></table>
<p style="margin:14px 0 16px 0;font-family:Arial,Helvetica,sans-serif;font-size:13px;color:#555555;">{n} notícias de {len(veics)} veículos · últimas 24 horas (13/12 09:15 a 14/12 09:15, horário de Bruxelas)</p>
{pod}
{card(D,True)}
{sec("Bélgica")}{"".join(card(x) for x in BE)}
{sec("Brasil")}{"".join(card(x) for x in BR)}
{sec("Tecnologia e IA")}{"".join(card(x) for x in TE)}
{sec("Economia e mundo")}{"".join(card(x) for x in EM)}
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin-top:8px;"><tr><td style="border-top:1px solid #DDDDDD;padding-top:12px;font-family:Arial,Helvetica,sans-serif;font-size:12px;line-height:1.5;color:#777777;">Montado automaticamente. Cada notícia foi conferida na fonte ou em segunda fonte. Ouça também no seu app de podcast: https://bdiehlc-bit.github.io/digest-podcast/feed.xml</td></tr></table>
</td></tr></table></td></tr></table></body></html>'''
open("email.html","w",encoding="utf-8").write(body)
print(n,len(veics),sorted(veics),len(body))
