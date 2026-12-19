"""Exportaciones peruanas de cobre. Ejecutar: python analysis/analisis.py"""
import argparse
from decimal import Decimal
from pathlib import Path
from urllib.request import Request, urlopen
import json
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW, CLEAN, OUT = ROOT/'data/raw', ROOT/'data/clean', ROOT/'outputs'
SERIES = {'PN38782BM': 'fob_millones', 'PN38783BM': 'miles_t'}
MESES = 'ene feb mar abr may jun jul ago sep oct nov dic'.split()
API = 'https://estadisticas.bcrp.gob.pe/estadisticas/series/api/{}/json/2022-1/2026-12/esp'

def obtener(codigo, consultar):
    # La consulta opcional nunca reemplaza la copia que sustenta el informe.
    p = RAW / (codigo + '.json')
    if consultar or not p.is_file():
        req = Request(API.format(codigo), headers={'Accept':'application/json'})
        with urlopen(req, timeout=45) as respuesta:
            b = respuesta.read()
        actual = json.loads(b)
        if not actual.get('periods') or 'cobre' not in actual['config']['series'][0]['name'].lower():
            raise ValueError('Revisar la respuesta del BCRP: '+codigo)
        if p.is_file():
            (OUT / ('consulta_'+codigo+'.json')).write_bytes(b)
            print(codigo, 'último dato disponible:',actual['periods'][-1]['name'],
                  '| coincide con la descarga guardada:',actual['periods']==json.loads(p.read_bytes())['periods'])
        else:
            p.parent.mkdir(exist_ok=True, parents=True)
            p.write_bytes(b)
    return json.loads(p.read_bytes())['periods']

def limpiar(filas, codigo, campo):
    tabla = pd.DataFrame([(f['name'], f['values'][0]) for f in filas],columns=['etiqueta','dato'])
    antes = len(tabla)
    partes = tabla.etiqueta.str.strip().str.lower().str.extract(r'([a-z]{3})\.?\s*(\d{4})$')
    mes = partes[0].map({n:i+1 for i,n in enumerate(MESES)} | {'set':9})
    fecha = pd.to_datetime(dict(year=partes[1],month=mes,day=1),errors='coerce')
    numero = pd.to_numeric(tabla.dato.astype(str).str.strip().str.replace(',','.',regex=False), errors='coerce')
    t = pd.DataFrame({'fecha':fecha,campo:numero})
    vacios = int(t.isna().any(axis=1).sum())
    repetidos = int(t.duplicated().sum())
    t = t.drop_duplicates().sort_values('fecha')
    if vacios or t.fecha.duplicated().any() or (t[campo]<=0).any() or not np.isfinite(t[campo]).all():
        raise ValueError('Faltantes, fechas incompatibles o cifras inválidas en '+codigo)
    # Si el BCRP añade periodos, conservar la ventana de la entrega.
    t = t[t.fecha.between('2022-01-01','2026-10-01')]
    if not pd.DatetimeIndex(t.fecha).equals(pd.date_range('2022-01','2026-10',freq='MS')):
        raise ValueError('Cobertura mensual incompleta en '+codigo)
    return t,dict(serie=codigo,antes=antes,faltantes=vacios,duplicados=repetidos,
                  limpios=antes-repetidos,en_ventana=len(t))

def cambio(nuevo,anterior):
    return (nuevo/anterior-1)*100

def ejecutar(consultar=False):
    for folder in (CLEAN, OUT, ROOT/'docs'):
        folder.mkdir(exist_ok=True,parents=True)
    datos, controles, originales = [], [], {}
    for codigo, campo in SERIES.items():
        originales[campo] = obtener(codigo,consultar)
        t,control = limpiar(originales[campo],codigo,campo)
        datos.append(t)
        controles.append(control)
    pd.DataFrame(controles).to_csv(OUT/'limpieza.csv',index=False)
    base = datos[0].merge(datos[1],on='fecha',how='outer',validate='one_to_one').sort_values('fecha')
    if base.isna().any().any():
        raise ValueError('Hay fechas sin pareja.')
    base['anio'] = base.fecha.dt.year
    base['mes'] = base.fecha.dt.month
    base['toneladas'] = base.miles_t*1000
    base['usd_t'] = base.fob_millones*1e6/base.toneladas
    base.to_csv(CLEAN/'historico.csv',index=False)
    comp = base[base.mes<=10].copy()
    if not (comp.groupby('anio').size()==10).all():
        raise ValueError('Se necesitan diez meses en cada año.')
    comp.to_csv(CLEAN/'enero_octubre.csv',index=False)
    anual = comp.groupby('anio').agg(fob_millones=('fob_millones','sum'),toneladas=('toneladas','sum'),
              media_t=('toneladas','mean'),mediana_t=('toneladas','median'),desv_t=('toneladas','std'),
              min_t=('toneladas','min'),max_t=('toneladas','max'))
    anual['usd_t'] = anual.fob_millones*1e6/anual.toneladas
    anual.to_csv(OUT/'periodos.csv')
    def corte(a):
        return comp[comp.anio==a].set_index('mes')[['fob_millones','toneladas','usd_t']].add_suffix('_'+str(a))
    meses = corte(2025).join(corte(2026),validate='one_to_one')
    meses['dif_t'] = meses.toneladas_2026-meses.toneladas_2025
    meses['saldo_t'] = meses.dif_t.cumsum()
    meses['cambio_t_pct'] = cambio(meses.toneladas_2026,meses.toneladas_2025)
    meses['cambio_fob_pct'] = cambio(meses.fob_millones_2026,meses.fob_millones_2025)
    meses.to_csv(OUT/'meses.csv')
    a,b = anual.loc[2025],anual.loc[2026]
    pct = {k:float(cambio(b[k],a[k])) for k in ['fob_millones','toneladas','usd_t']}
    # Verificación independiente: Decimal sobre el texto del JSON sin usar el DataFrame.
    chequeos=[]
    for anio in (2025,2026):
        for campo,f in originales.items():
            valores=[Decimal(x['values'][0]) for x in f if x['name'].endswith(str(anio))
                     and x['name'][:3].lower() in MESES[:10]]
            assert len(valores)==10
            control = sum(valores)*(1000 if campo=='miles_t' else 1)
            obtenido = anual.loc[anio,'toneladas' if campo=='miles_t' else campo]
            assert abs(float(control)-obtenido)<1e-6
            chequeos.append(dict(anio=anio,unidad='toneladas' if campo=='miles_t' else campo,
                                 suma_json=str(control),suma_pandas=obtenido))
    pd.DataFrame(chequeos).to_csv(OUT/'verificacion.csv',index=False)
    assert abs(meses.saldo_t.iloc[-1]-(b.toneladas-a.toneladas))<1e-6
    assert abs((1+pct['toneladas']/100)*(1+pct['usd_t']/100)-(1+pct['fob_millones']/100))<1e-10
    resumen=dict(observaciones_iniciales=sum(d['antes'] for d in controles),
        observaciones_limpias=sum(d['limpios'] for d in controles),meses_unidos=len(base),
        meses_comparables=len(comp),variaciones=pct,diferencia_t=float(b.toneladas-a.toneladas),
        diferencia_millones=float(b.fob_millones-a.fob_millones),
        saldo_sep_t=float(meses.loc[9,'saldo_t']),var_hasta_sep=float(cambio(meses.toneladas_2026[:9].sum(),meses.toneladas_2025[:9].sum())),
        alzas=int((meses.dif_t>0).sum()),bajas=int((meses.dif_t<0).sum()))
    (OUT/'resumen.json').write_text(json.dumps(resumen,indent=2),encoding='utf-8')
    print(anual.round(2).to_string()); print(resumen)
    return anual,meses,resumen

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--consultar',action='store_true',help='Contrasta la API con la copia histórica sin sustituirla.')
    ejecutar(p.parse_args().consultar)
    from figuras import graficar
    from pagina import generar
    graficar(OUT)
    generar(OUT, ROOT/'docs')
    print('Listo. Abrir docs/index.html')
