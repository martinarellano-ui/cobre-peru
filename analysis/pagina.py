"""La web recibe únicamente resultados de Python, no recalcula indicadores."""
import base64
import json
from pathlib import Path
import pandas as pd
from figuras import numero as n

def uri(p,tipo):
    return f'data:{tipo};base64,'+base64.b64encode(p.read_bytes()).decode('ascii')

def generar(out,docs):
    per=pd.read_csv(out/'periodos.csv',index_col='anio')
    meses=pd.read_csv(out/'meses.csv')
    r=json.loads((out/'resumen.json').read_text())
    etiquetas='Enero Febrero Marzo Abril Mayo Junio Julio Agosto Septiembre Octubre'.split()
    params=dict(var=n(r['variaciones']['fob_millones'],2,True),vol=n(r['variaciones']['toneladas'],2,True),
                uni=n(r['variaciones']['usd_t'],2,True),brecha=n(abs(r['diferencia_t'])),
                saldo=n(r['saldo_sep_t']),oct=n(abs(meses.iloc[-1].dif_t)),
                hoy=n(per.loc[2026,'usd_t']),ayer=n(per.loc[2025,'usd_t']),
                valor=n(per.loc[2026,'fob_millones']),valor25=n(per.loc[2025,'fob_millones']),
                vol26=n(per.loc[2026,'toneladas']),vol25=n(per.loc[2025,'toneladas']),
                figs1=uri(out/'01_variacion.png','image/png'),figs2=uri(out/'02_meses.png','image/png'),
                figs3=uri(out/'03_unitario.png','image/png'),
                csv=uri(out/'meses.csv','text/csv'),periodos=uri(out/'periodos.csv','text/csv'))
    botones, paneles=[],[]
    for i,row in enumerate(meses.itertuples()):
        nombre=etiquetas[i]
        botones.append(f'<button aria-label="{nombre}" aria-pressed="{str(i==9).lower()}" aria-controls="m{i}">{nombre[:3]}</button>')
        titulos=[(nombre+' 2025',row.toneladas_2025),(nombre+' 2026',row.toneladas_2026),
                 ('Diferencia en el mes',row.dif_t),('Saldo desde enero',row.saldo_t)]
        campos=''.join(f'<div><dt>{k}</dt><dd>{n(v,0,j>=2)} t</dd></div>' for j,(k,v) in enumerate(titulos))
        oculto=' hidden' if i<9 else ''
        paneles.append(f'<dl id="m{i}"{oculto}>{campos}</dl>')
    params.update(botones=''.join(botones),paneles=''.join(paneles))
    html=Path(__file__).with_name('plantilla.html').read_text(encoding='utf-8')
    for k,v in params.items():
        html=html.replace('{{'+k+'}}',str(v))
    assert '{{' not in html
    (docs/'index.html').write_text(html,encoding='utf-8')
