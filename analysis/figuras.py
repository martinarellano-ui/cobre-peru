"""Figuras para el informe y la web; las series se leen de las tablas de salida."""
import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import pandas as pd
import numpy as np

TINTA,VERDE,COBRE,GRIS='#162f3c','#046961','#ae451a','#455e67'
def numero(x,n=0,signo=False):
    s = format(abs(x),f',.{n}f').replace(',',' ').replace('.',',')
    return ('−' if x<0 else '+' if signo and x>0 else '')+s

def marco(titulo, eje, codigo='PN38782BM y PN38783BM', izq=.12):
    fig=plt.figure(figsize=(9.4,4.05),facecolor='white')
    ax=fig.add_axes([izq,.255,.97-izq,.545])
    fig.text(.026,.89,titulo,size=16,weight='bold',color=TINTA)
    fig.text(.026,.046,'Fuente: BCRPData, '+codigo+'. Cálculos propios. Enero a octubre de cada año.',size=10,color=GRIS)
    ax.tick_params(length=0,pad=6,colors=GRIS,labelsize=11)
    ax.spines[:].set_visible(False)
    ax.grid(axis=eje,color='#dde5e7',lw=.85)
    ax.set_axisbelow(True)
    return fig,ax

def graficar(out):
    tabla=pd.read_csv(out/'periodos.csv')
    mes=pd.read_csv(out/'meses.csv')
    tasas=json.loads((out/'resumen.json').read_text())['variaciones']
    fig,ax=marco('Perú: variación de las exportaciones de cobre','x',izq=.226)
    for i,(k,n) in enumerate([('fob_millones','Valor FOB'),('toneladas','Toneladas'),('usd_t','Valor por tonelada')]):
        v=tasas[k]
        c=VERDE if v>=0 else COBRE
        ax.barh(2-i,v,.56,color=c)
        ax.text(v+(1 if v>=0 else -1),2-i,numero(v,2,True)+' %',va='center',
                ha='left' if v>=0 else 'right',color=c,fontsize=12,weight='bold')
    ax.set_yticks([0,1,2],['Valor por tonelada','Toneladas','Valor FOB'])
    ax.axvline(0,color=GRIS,lw=1)
    ax.set_xlim(-15,56)
    ax.set_xlabel('Variación de 2026 frente a 2025 (%)',color=TINTA,fontsize=11,labelpad=6)
    fig.savefig(out/'01_variacion.png',dpi=200)
    plt.close(fig)

    fig,ax=marco('Cobre: ¿qué meses sumaron o restaron toneladas?','y','PN38783BM',.133)
    for row in mes.itertuples():
        y=row.dif_t/1000
        c=VERDE if y>=0 else COBRE
        ax.bar(row.mes,y,.64,color=c)
        ax.text(row.mes,y+(4 if y>=0 else -4),numero(y,1,True),va='bottom' if y>=0 else 'top',
                ha='center',color=c,weight='bold',size=10.8)
    ax.set_xlim(.47,10.53)
    ax.set_ylim(-110,76)
    ax.axhline(0,color=GRIS,lw=.9)
    ax.set_xticks(range(1,11),'Ene Feb Mar Abr May Jun Jul Ago Sep Oct'.split())
    ax.set_yticks([-100,-50,0,50])
    ax.set_xlabel('Mes de 2026 frente al mismo mes de 2025',color=TINTA,size=11,labelpad=6)
    ax.set_ylabel('Diferencia (miles de t)',color=TINTA,size=11)
    fig.savefig(out/'02_meses.png',dpi=200)
    plt.close(fig)

    fig,ax=marco('Cobre: valor FOB por tonelada exportada en el Perú','y',izq=.15)
    ax.plot(tabla.anio,tabla.usd_t,'o-',lw=2.8,ms=9,color=VERDE)
    ax.set_xlim(2021.68,2026.34)
    ax.set_ylim(6300,17400)
    ax.set_xticks(tabla.anio)
    ax.set_yticks(np.arange(8000,16001,2000))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda x,i:numero(x)))
    for r in tabla.itertuples():
        ax.text(r.anio-(.1 if r.anio==2025 else 0),r.usd_t+790,numero(r.usd_t),ha='center',color=TINTA,weight='bold',size=12)
    ax.set_ylabel('US$ por tonelada',size=11,color=TINTA)
    ax.set_xlabel('Año de referencia',size=11,color=TINTA,labelpad=6)
    fig.savefig(out/'03_unitario.png',dpi=200)
    plt.close(fig)
