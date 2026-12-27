"""Reproduce el gráfico y la tabla de la portada con cinco cierres anuales del IPC."""
import csv
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

BASE = Path(__file__).resolve().parent
MONTO = Decimal("1000")


def leer():
    with (BASE / "ipc.csv").open(encoding="utf-8", newline="") as f:
        datos = [(r["periodo"], Decimal(r["ipc"]), Decimal(r["inflacion_oficial_pct"]) if r["inflacion_oficial_pct"] else None) for r in csv.DictReader(f)]
    if [p for p, _, _ in datos] != [f"{y}-12" for y in range(2021, 2026)]:
        raise ValueError("Se necesita cada diciembre de 2021 a 2025, en orden.")
    if any(not i.is_finite() or i <= 0 for _, i, _ in datos):
        raise ValueError("El IPC debe ser positivo y finito.")
    return datos


def calcular(datos):
    inicio = previo = datos[0][1]
    for j, (fecha, ipc, oficial) in enumerate(datos):
        anual = (ipc / previo - 1) * 100 if j else None
        costo = MONTO * ipc / inicio
        poder = MONTO * inicio / ipc
        if j and (oficial is None or abs(anual - oficial) > Decimal("0.02")):
            raise ValueError("Revisar la variación oficial y los niveles del IPC en " + fecha)
        yield (fecha, ipc, oficial, costo, poder, anual)
        previo = ipc


def centimos(x):
    return str(x.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def grafico(filas):
    # Dos escalas, sin doble eje. Las barras conservan un origen en cero.
    s = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 392" role="img" aria-labelledby="t d">',
         '<title id="t">Lima Metropolitana. Inflación y poder de compra de mil soles</title>',
         '<desc id="d">Inflación entre diciembres y poder de compra en soles de diciembre de 2021.</desc>',
         '<rect width="960" height="392" rx="12" fill="#f6f7f4"/>',
         '<g font-family="Arial, Liberation Sans, sans-serif" fill="#173943">']
    def label(x,y,t,size=14,anchor="start",color="#173943",peso=400):
        s.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{color}" font-weight="{peso}">{t}</text>')
    label(33,37,"LIMA METROPOLITANA     /     CIERRES DE DICIEMBRE",14,color="#096859",peso=700)
    label(926,37,"2021 – 2025",14,"end")
    label(33,83,"Inflación anual",23,peso=700)
    label(502,83,"Poder de compra de S/ 1 000",23,peso=700)
    label(33,109,"Variación del IPC frente al diciembre anterior",16)
    label(502,109,"En soles de diciembre de 2021",16)
    s.append('<path d="M474 65V328 M32 346H928" stroke="#c9d6d0"/>')
    for x0,x1 in ((36,441),(503,926)):
        s.append(f'<path d="M{x0} 295H{x1}" stroke="#a5b7b2"/>')
    factor=127/max(float(f[2]) for f in filas[1:])
    for j,(periodo,_,v,_,_,_) in enumerate(filas[1:]):
        x=89+j*99
        h=round(float(v)*factor,2)
        s.append(f'<rect x="{x-27}" y="{295-h}" width="54" height="{h}" rx="3" fill="#236d68"/>')
        label(x,284-h,centimos(v).replace(".",",")+" %",16,"middle",peso=700)
        label(x,320,periodo[:4],15,"middle")
    top=max(f[4] for f in filas)
    span=top-min(f[4] for f in filas) or Decimal(1)
    puntos=[(539+88*j,round(165+111*float((top-f[4])/span),2)) for j,f in enumerate(filas)]
    coords=" ".join(f"{x},{y}" for x,y in puntos)
    s.append(f'<polyline points="{coords}" stroke="#ab4c2e" fill="none" stroke-width="3.5"/>')
    for (x,y),(p,_,_,_,real,_) in zip(puntos,filas):
        s.append(f'<circle cx="{x}" cy="{y}" r="5" fill="#ab4c2e"/>')
        label(x,y-22,centimos(real).replace(".",",").replace("1000","1 000"),16,"middle",peso=700)
        label(x,320,p[:4],15,"middle")
    label(33,373,"Fuente  ·  BCRPData, series PN01272PM y PN38705PM. Monto nominal fijo de S/ 1 000.",14,color="#455f60")
    s.append("</g></svg>")
    return "\n".join(s)+"\n"


if __name__ == "__main__":
    datos = list(calcular(leer()))
    with (BASE / "resultados.csv").open("w", encoding="utf-8", newline="") as f:
        out = csv.writer(f,lineterminator="\n")
        out.writerow(["periodo","ipc","inflacion_oficial_pct","costo_equivalente_pen","poder_compra_pen_dic2021","inflacion_ipc_redondeado_pct"])
        for p,idx,v,c,r,aprox in datos:
            out.writerow([p,centimos(idx),"" if v is None else centimos(v),centimos(c),centimos(r),"" if aprox is None else centimos(aprox)])
    (BASE / "comparacion.svg").write_text(grafico(datos),encoding="utf-8")
    print("Resultados guardados en", BASE)
