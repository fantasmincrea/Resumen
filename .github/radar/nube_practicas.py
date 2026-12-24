"""Búsqueda diaria de prácticas desde GitHub. Uso: python nube_practicas.py salida.json"""
import json
import sys
from datetime import date, datetime, timedelta

import buscar_avisos as b

# La PC deja las suyas en la web; esta búsqueda, en la rama "vacantes"
ANTERIORES = (
    "https://raw.githubusercontent.com/fantasmincrea/Resumen/vacantes/vacantes.json",
    "https://fantasmincrea.github.io/Resumen/vacantes.json",
)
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


def main() -> None:
    avisos: list[str] = []
    b.avisar = avisos.append
    b.SEGUNDOS_LECTURA = 300  # el trabajo de GitHub tiene 10 minutos en total
    previos = []
    for url in ANTERIORES:
        try:
            previos.append(json.loads(b._fetch(url)))
        except Exception as e:
            print(f"Sin datos anteriores en {url}: {e}")
    previo = max(previos, key=_fecha, default={})
    b.DESCARTADOS.update(previo.get("descartados", []))
    nuevos = b.buscar(previo.get("jobs", []))
    por_portal = {p: sum(j["portal"] == p for j in nuevos) for p in ("Computrabajo", "Prácticas.pe", "ConvocatoriasDeTrabajo", "Bumeran", "Indeed")}
    print(por_portal, *avisos, sep="\n")
    if not nuevos:
        sys.exit("Ningún portal respondió: se queda la lista anterior")
    jobs = juntar(nuevos, previo, date.today())
    datos = {"fecha": datetime.now().strftime("%d/%m/%Y %H:%M"), "jobs": jobs, "revision": {"portales": por_portal, "avisos": avisos[:10]}, "descartados": sorted(b.DESCARTADOS)}
    with open(sys.argv[1], "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False)


if __name__ == "__main__":
    main()
