"""Taller original y práctica adicional de propinas con inferencia Mamdani."""
from pathlib import Path
import csv
import json
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

BASE=Path(__file__).resolve().parent
SALIDA=BASE/'resultados'

def construir_sistema(regla_extra=False):
    comida=ctrl.Antecedent(np.arange(0,11,1),'comida')
    servicio=ctrl.Antecedent(np.arange(0,11,1),'servicio')
    propina=ctrl.Consequent(np.arange(0,26,1),'propina')
    comida.automf(names=['mala','regular','buena'])
    servicio.automf(names=['mala','regular','buena'])
    propina['baja']=fuzz.trimf(propina.universe,[0,0,13])
    propina['media']=fuzz.trimf(propina.universe,[0,13,25])
    propina['alta']=fuzz.trimf(propina.universe,[13,25,25])
    reglas=[ctrl.Rule(servicio['mala']|comida['mala'],propina['baja']),
            ctrl.Rule(servicio['regular'],propina['media']),
            ctrl.Rule(servicio['buena']|comida['buena'],propina['alta'])]
    if regla_extra:
        reglas.append(ctrl.Rule(comida['regular']&servicio['regular'],propina['media']))
    return ctrl.ControlSystem(reglas), (comida,servicio,propina)

def calcular(comida,servicio,regla_extra=False):
    if not all(0<=v<=10 for v in [comida,servicio]):
        raise ValueError('Comida y servicio deben estar entre 0 y 10.')
    control,variables=construir_sistema(regla_extra)
    sim=ctrl.ControlSystemSimulation(control)
    sim.input['comida']=comida
    sim.input['servicio']=servicio
    sim.compute()
    return float(sim.output['propina']),sim,variables

def main():
    SALIDA.mkdir(exist_ok=True)
    operaciones={'OR':max(.8,.4),'AND':min(.8,.4),'NOT':round(1-.8,2)}
    print('Ejercicio 1:',operaciones)
    principal,sim,variables=calcular(6.5,9.8)
    variables[2].view(sim=sim)
    plt.gcf().savefig(SALIDA/'propina.png',dpi=170,bbox_inches='tight')
    plt.close('all')
    fig,axes=plt.subplots(1,3,figsize=(13,3.5))
    for ax,var in zip(axes,variables):
        for name,term in var.terms.items():
            ax.plot(var.universe,term.mf,label=name)
        ax.set_title(var.label.capitalize()); ax.set_ylabel('Pertenencia'); ax.legend()
    fig.tight_layout(); fig.savefig(SALIDA/'funciones_pertenencia.png',dpi=170); plt.close(fig)
    casos=[]
    for c,s,ref in [(2,3,10.84),(5,5,12.67),(9,9,16.81),(2,9,13.06)]:
        valor,_,_=calcular(c,s)
        extra,_,_=calcular(c,s,True)
        casos.append({'comida':c,'servicio':s,'propina':round(valor,6),'referencia':ref,'con_regla_extra':round(extra,6)})
        assert abs(valor-ref)<.01
        print(c,s,round(valor,2),'%')
    assert abs(principal-19.85)<.01
    with (SALIDA/'tabla_propinas.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=casos[0]);w.writeheader();w.writerows(casos)
    valores=np.linspace(0,10,21)
    surface=np.array([[calcular(c,s)[0] for c in valores] for s in valores])
    fig,ax=plt.subplots(figsize=(6,5))
    im=ax.imshow(surface,origin='lower',extent=(0,10,0,10),aspect='auto',cmap='viridis',vmin=0,vmax=25)
    ax.set(xlabel='Calidad de comida',ylabel='Calidad de servicio',title='Superficie de propina (%)')
    fig.colorbar(im,ax=ax,label='Propina (%)');fig.tight_layout();fig.savefig(SALIDA/'superficie.png',dpi=170);plt.close(fig)
    datos={'operaciones':operaciones,'caso_principal':principal,'casos':casos,'rango_superficie':[float(surface.min()),float(surface.max())]}
    (SALIDA/'metricas.json').write_text(json.dumps(datos,ensure_ascii=False,indent=2),encoding='utf8')
    print('Propina principal:',round(principal,2),'%')
    return datos

if __name__=='__main__':
    main()
