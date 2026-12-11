import json, html
A='#1F3A5F'
F='font-family:Arial,Helvetica,sans-serif;'
def item(t,link,res,pq,veic,data,dest=False):
    e=lambda s: html.escape(s, quote=True)
    if dest:
        head=f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#EEF2F7" style="margin:0 0 14px 0;"><tr><td bgcolor="#EEF2F7" style="background-color:#EEF2F7;border-left:4px solid {A};padding:16px 18px;"><p style="margin:0 0 6px 0;{F}font-size:11px;font-weight:bold;letter-spacing:1px;color:{A};text-transform:uppercase;">Destaque</p>'
    else:
        head=f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#FFFFFF" style="margin:0 0 14px 0;"><tr><td bgcolor="#FFFFFF" style="background-color:#FFFFFF;padding:16px 18px;">'
    return head+f'<p style="margin:0 0 6px 0;{F}font-size:17px;line-height:1.35;font-weight:bold;color:{A};"><a href="{e(link)}" style="color:{A};text-decoration:none;">{e(t)}</a></p><p style="margin:0 0 8px 0;{F}font-size:14px;line-height:1.6;color:#222222;">{e(res)}</p><p style="margin:0 0 8px 0;{F}font-size:14px;line-height:1.6;color:#222222;"><b>Por que importa:</b> {e(pq)}</p><p style="margin:0;{F}font-size:12px;line-height:1.5;color:#666666;">{e(veic)} · {data} · <a href="{e(link)}" style="color:{A};">Ler a matéria</a></p></td></tr></table>\n'
def sec(n):
    return f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:10px 0 10px 0;"><tr><td style="border-top:2px solid {A};padding-top:10px;{F}font-size:13px;font-weight:bold;letter-spacing:1px;text-transform:uppercase;color:{A};">{n}</td></tr></table>\n'
D=json.load(open('/home/user/digest-podcast/podcast/noticias.json',encoding='utf-8'))
out=f'''<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body style="margin:0;padding:0;background-color:#FFFFFF;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#FFFFFF"><tr><td align="center" bgcolor="#FFFFFF" style="background-color:#FFFFFF;padding:16px 8px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="max-width:640px;"><tr><td>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="{A}"><tr><td bgcolor="{A}" style="background-color:{A};padding:20px 22px;"><p style="margin:0;{F}font-size:24px;font-weight:bold;color:#FFFFFF;">Digest Diário</p><p style="margin:4px 0 0 0;{F}font-size:14px;color:#FFFFFF;">Sexta-feira, 11 de dezembro de 2026</p></td></tr></table>
<p style="margin:14px 0 16px 0;{F}font-size:13px;color:#555555;">18 notícias de 9 veículos · últimas 24 horas (10/12 09:15 a 11/12 09:15, horário de Bruxelas)</p>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#EEF2F7" style="margin:0 0 14px 0;"><tr><td bgcolor="#EEF2F7" style="background-color:#EEF2F7;padding:14px 18px;"><p style="margin:0 0 10px 0;{F}font-size:14px;color:#222222;"><b>Ouvir o resumo desta edição</b> · 5:40 min, com Ana e Leo</p><table role="presentation" cellpadding="0" cellspacing="0" border="0" bgcolor="{A}"><tr><td bgcolor="{A}" style="background-color:{A};padding:10px 18px;"><a href="https://bdiehlc-bit.github.io/digest-podcast/?ep=2026-12-11" style="{F}font-size:14px;font-weight:bold;color:#FFFFFF;text-decoration:none;">Ouvir agora</a></td></tr></table></td></tr></table>
'''
out+=item(*D['destaque'],dest=True)
for s in ['Bélgica','Brasil','Tecnologia e IA','Economia e mundo']:
    if D[s]:
        out+=sec(s)
        for it in D[s]: out+=item(*it)
out+=f'''<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin-top:8px;"><tr><td style="border-top:1px solid #DDDDDD;padding-top:12px;{F}font-size:12px;line-height:1.5;color:#777777;">Montado automaticamente. Cada notícia foi conferida na fonte ou em segunda fonte. Ouça também no seu app de podcast: https://bdiehlc-bit.github.io/digest-podcast/feed.xml</td></tr></table>
</td></tr></table></td></tr></table></body></html>'''
open('/home/user/digest-podcast/podcast/email.html','w',encoding='utf-8').write(out)
print(len(out))
