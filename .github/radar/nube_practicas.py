"""Búsqueda diaria de prácticas desde GitHub. Uso: python nube_practicas.py salida.json"""
import json
import os
import subprocess
import sys
import urllib.request
from datetime import date, datetime, timedelta
from pathlib import Path

import buscar_avisos as b

# La PC deja las suyas en este repositorio (la web tarda unos minutos en mostrarlas); esta búsqueda, en la rama "vacantes"
DE_LA_PC = Path(__file__).resolve().parents[2] / "vacantes.json"
DE_LA_NUBE = "https://raw.githubusercontent.com/fantasmincrea/Resumen/vacantes/vacantes.json"
DIAS_SIN_VERLO = 5


def _fecha(d: dict) -> datetime:
    try:
        return datetime.strptime(d["fecha"], "%d/%m/%Y %H:%M")
    except (KeyError, ValueError):
        return datetime.min


def juntar(nuevos: list[dict], previo: dict, hoy: date) -> list[dict]:
    """Si un portal no respondió hoy, conserva unos días sus avisos que no han cerrado."""
    respondieron = {j["portal"] for j in nuevos}
    limite = (hoy - timedelta(days=DIAS_SIN_VERLO)).isoformat()
    visto_antes = _fecha(previo).date().isoformat() if previo.get("jobs") else ""
    guardados = []
    for j in previo.get("jobs", []):
        j.setdefault("visto", visto_antes)
        if j["portal"] not in respondieron and j["visto"] >= limite and (not j.get("cierre") or j["cierre"] >= hoy.isoformat()):
            guardados.append(j)
    return [{**{k: j.get(k, "") for k in b.CAMPOS}, "visto": j.get("visto") or hoy.isoformat()} for j in nuevos] + guardados


def unir_previos(previos: list[dict]) -> dict:
    """Lo más nuevo manda, pero lo que solo conocía la otra lista también se revisa."""
    orden = sorted(previos, key=_fecha)
    jobs = {j["url"]: j for d in orden for j in d.get("jobs", []) if j.get("url")}
    return {"fecha": orden[-1]["fecha"] if orden else "", "jobs": list(jobs.values()), "descartados": sorted({x for d in orden for x in d.get("descartados", [])})}


def avisar_mejores(jobs: list[dict], antes: dict, ahora: datetime) -> dict:
    """A las 9 am manda al celular las 3 vacantes que mejor van con el CV. Devuelve qué se avisó, para no repetir.

    RADAR_AVISO es un secreto del repositorio: {"tema", "saberes", "soy"}. Sin él no se avisa nada."""
    hoy = ahora.date().isoformat()
    if not os.environ.get("RADAR_AVISO") or antes.get("dia") == hoy or ahora.hour >= 12:
        return antes
    try:
        yo = json.loads(os.environ["RADAR_AVISO"])
        datos = Path(os.environ.get("RUNNER_TEMP", ".")) / "mejores.json"
        datos.write_text(json.dumps({"jobs": jobs, "vistos": antes.get("urls", []), "hoy": hoy}, ensure_ascii=False), encoding="utf-8")
        r = subprocess.run(["node", str(Path(__file__).with_name("mejores.js")), str(datos)], capture_output=True, text=True, encoding="utf-8", timeout=60, check=True,
                           env={**os.environ, "RADAR_YO": json.dumps({"saberes": yo["saberes"], "soy": yo["soy"]})})
        tres = json.loads(r.stdout)
        if not tres:
            return antes
        lineas = [f"{i}. {x['puesto']} · {x['empresa']}" + (f" (cierra {x['cierre'][8:]}/{x['cierre'][5:7]})" if x["cierre"] else "") + (f". No está en tu CV: {', '.join(x['faltan'][:3])}" if x["faltan"] else "") for i, x in enumerate(tres, 1)]
        aviso = {"topic": yo["tema"], "title": "Radar: las mejores para ti hoy", "message": "\n".join(lineas), "click": "https://fantasmincrea.github.io/Resumen/practicas.html"}
        nueve = ahora.replace(hour=9, minute=0, second=0, microsecond=0)
        if (nueve - ahora).total_seconds() > 60:
            aviso["delay"] = str(int(nueve.timestamp()))  # ntfy lo guarda y lo entrega a esa hora
        urllib.request.urlopen(urllib.request.Request("https://ntfy.sh/", json.dumps(aviso).encode("utf-8"), {"Content-Type": "application/json"}), timeout=20).close()
    except Exception as e:  # el aviso no debe impedir que se guarden las vacantes
        print("No se pudo avisar:", type(e).__name__)
        return antes
    return {"dia": hoy, "urls": (antes.get("urls", []) + [x["url"] for x in tres])[-60:]}


def main() -> None:
    avisos: list[str] = []
    b.avisar = avisos.append
    b.SEGUNDOS_LECTURA = 300  # el trabajo de GitHub tiene 10 minutos en total
    previos = []
    for origen, leer in ((DE_LA_PC, lambda: DE_LA_PC.read_text(encoding="utf-8")), (DE_LA_NUBE, lambda: b._fetch(DE_LA_NUBE))):
        try:
            previos.append(json.loads(leer()))
        except Exception as e:
            print(f"Sin datos anteriores en {origen}: {e}")
    previo = unir_previos(previos)
    b.DESCARTADOS.update(previo.get("descartados", []))
    nuevos = b.buscar(previo.get("jobs", []))
    por_portal = {p: sum(j["portal"] == p for j in nuevos) for p in ("Computrabajo", "Prácticas.pe", "ConvocatoriasDeTrabajo", "Bumeran", "Indeed")}
    print(por_portal, *avisos, sep="\n")
    if not nuevos:
        sys.exit("Ningún portal respondió: se queda la lista anterior")
    jobs = juntar(nuevos, previo, date.today())
    aviso = avisar_mejores(jobs, max((p.get("aviso") or {} for p in previos), key=lambda a: a.get("dia", ""), default={}), datetime.now())
    datos = {"fecha": datetime.now().strftime("%d/%m/%Y %H:%M"), "jobs": jobs, "aviso": aviso, "revision": {"portales": por_portal, "avisos": avisos[:10]}, "descartados": sorted(b.DESCARTADOS)}
    with open(sys.argv[1], "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False)


if __name__ == "__main__":
    main()
