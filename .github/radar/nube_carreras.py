"""Vacantes de cada carrera, buscadas desde GitHub. Uso: python nube_carreras.py CARPETA

Deja CARPETA/<carrera>/vacantes.json. Radar pide solo la de la persona, según su CV. La de mecatrónica la hace nube_practicas.py.
"""
import hashlib
import json
import re
import sys
import time
import unicodedata
from datetime import date, datetime, timedelta
from pathlib import Path

import buscar_avisos as b

AQUI = Path(__file__).resolve().parent
_TEXTO = (AQUI / "carreras.json").read_text(encoding="utf-8")
CARRERAS = json.loads(_TEXTO)
REGLAS = 2  # subirlo cuando cambie lo que se acepta: así se revisa otra vez lo descartado
VERSION = str(REGLAS) + hashlib.md5(_TEXTO.encode("utf-8")).hexdigest()[:10]
SEGUNDOS = 2100  # lo que no alcance se lee en la siguiente vuelta
PAGINAS = 8  # como máximo; se deja antes si la página ya casi no trae avisos de la carrera. La de "practicante" se recorre entera
POR_CARRERA = 450  # para que el celular no cargue de más: primero las prácticas
POR_LISTA = 45  # avisos de Prácticas.pe por carrera
DIAS_SIN_VERLO = 2
HORAS_ENTRE_VUELTAS = 10
_PIDE = re.compile(r"(?:ingenier|\bing\b|carrera|estudiante|egresad|bachiller|tecnic[oa]s? (?:en|de)|formacion|licenciad|titulad|universitari|practicante)[^\n]{0,220}")


def norm(t: str) -> str:
    t = unicodedata.normalize("NFD", str(t or ""))
    return "".join(c for c in t if not unicodedata.combining(c)).lower()


for _c in CARRERAS:
    _c["rn"], _c["rt"] = re.compile(_c["nombres"]), re.compile(_c["titulo"] or r"(?!)")


def carreras_de(titulo: str, texto: str) -> list[str]:
    """Manda la carrera que el aviso pide; si no nombra ninguna, la que se deduce del título."""
    t = norm(titulo)
    pide = " ; ".join([t, *_PIDE.findall(norm(texto))])
    return [c["id"] for c in CARRERAS if c["rn"].search(pide)] or [c["id"] for c in CARRERAS if c["rt"].search(t)]


_MANDO = re.compile(r"\bl[ií]der\b|\blead(er)?\b|\bhead\b|director|subgerente|encargad|administrador de (tienda|local)|especialista|arquitecto de (software|soluciones)", re.I)


def de_entrada(titulo: str, texto: str, ids: list[str]) -> bool:
    """Prácticas y puestos que un estudiante o recién egresado puede tomar: ni de mando ni con 2 años o más de experiencia."""
    if b._PRACTICA.search(titulo):
        return True
    ensena = {"educacion", "deporte", "artes"} & set(ids) and re.search(r"docente|profesor|instructor", titulo, re.I)
    if (b._OTRO_PUESTO.search(titulo) and not ensena) or _MANDO.search(titulo):
        return False
    anios = [int(a) for a in re.findall(r"\b(\d{1,2})\s*(?:\(\w+\)\s*)?(?:a\s*\d+\s*)?años?\s*(?:\w+\s+){0,2}experiencia", texto, re.I)]
    anios += [int(a) for a in re.findall(r"experiencia[^.\n]{0,40}?\b(\d{1,2})\s*(?:\(\w+\)\s*)?años?", texto, re.I)]
    return max((a for a in anios if a < 16), default=0) < 2


def cargar(carpeta: Path) -> tuple[dict[str, dict], dict]:
    """Lo de la vuelta anterior: código del aviso -> aviso con sus carreras."""
    antes: dict[str, dict] = {}
    for c in CARRERAS:
        f = carpeta / c["id"] / "vacantes.json"
        for j in json.loads(f.read_text(encoding="utf-8"))["jobs"] if f.exists() else []:
            antes.setdefault(b._clave(j["url"]), {**j, "carreras": []})["carreras"].append(c["id"])
    e = carpeta / "estado.json"
    return antes, json.loads(e.read_text(encoding="utf-8")) if e.exists() else {}


def en_orden(lista: dict[str, str]) -> list[str]:
    """Primero uno de cada carrera, luego otro: si el tiempo no alcanza, ninguna se queda sin avisos."""
    van: dict[str, int] = {}
    turno = {}
    for u, t in lista.items():
        ids = [c["id"] for c in CARRERAS if c["rt"].search(norm(t))] or ["?"]
        menos = min(ids, key=lambda i: van.get(i, 0))
        van[menos] = van.get(menos, 0) + 1
        turno[u] = (van[menos], not b._PRACTICA.search(t))
    return sorted(lista, key=turno.get)


def buscar(carpeta: Path) -> None:
    antes, estado = cargar(carpeta)
    if estado.get("version") != VERSION:
        # Cambiaron las carreras: lo ya leído se reparte de nuevo y lo descartado merece otra mirada
        for j in antes.values():
            j["carreras"] = sorted({*j["carreras"], *(i for i in carreras_de(j["title"], j.get("completa", "")) if i != "mecatronica")})
        estado = {}
    try:
        hace = (datetime.now() - datetime.fromisoformat(estado["fecha"])).total_seconds() / 3600
        if hace < HORAS_ENTRE_VUELTAS and not estado.get("pendientes"):
            return print(f"La última vuelta fue hace {hace:.0f} h y no quedó nada pendiente")
    except (KeyError, ValueError):
        pass
    fin, hoy = time.monotonic() + SEGUNDOS, date.today().isoformat()
    limite = (date.today() - timedelta(days=DIAS_SIN_VERLO)).isoformat()
    listo: dict[str, dict] = {}
    cortado = False

    def anotar(clave: str, job: dict, ids: list[str]) -> None:
        job["carreras"] = sorted({*job.get("carreras", []), *ids})
        listo[clave] = {**job, "visto": hoy}

    # Computrabajo: las listas
    lista: dict[str, str] = {}
    propias = {q: c for c in CARRERAS for q in c["buscar"]}
    for q, maximo in [("practicante", 200)] + [(q, PAGINAS) for q in propias]:
        n = 1
        while not cortado and n <= maximo:
            try:
                total, links = b._pagina_computrabajo(q, n)
            except Exception as e:
                cortado = getattr(e, "code", 0) in (403, 429)
                print(f"Error en la lista {q} p{n}: {e}")
                break
            sirven = {u: x for u, x in links.items() if b._PRACTICA.search(x) or any(c["rt"].search(norm(x)) for c in CARRERAS)}
            lista.update(sirven)
            suyos = sum(bool(propias[q]["rt"].search(norm(x))) for x in links.values()) if q in propias else 20
            if not links or n * 20 >= total or suyos < 6:
                break
            n += 1
            time.sleep(0.4)
    print(f"Computrabajo: {len(lista)} avisos en las listas")
    descartados = set(estado.get("descartados", []))
    nuevos = {}
    for u, t in lista.items():
        k = b._clave(u)
        if k in antes:
            anotar(k, antes[k], [])
        elif k not in descartados:
            nuevos[u] = t
    if lista and not cortado:
        descartados &= {b._clave(u) for u in lista}

    # Prácticas.pe: una lista por carrera
    pe: dict[str, tuple[dict, set]] = {}
    for c in CARRERAS:
        for nombre in c["pe"]:
            try:
                pagina = b._fetch(f"https://www.practicas.pe/pre-profesional-de-{nombre}.html")
            except Exception as e:
                print(f"Error en Prácticas.pe {nombre}: {e}")
                continue
            js = [j for a in re.findall(r"<article.*?</article>", pagina, re.S) if (j := b._leer_practica_pe(a))]
            js.sort(key=lambda j: (not re.search(r"Lima|Callao", j["location"]), "Preprof" not in j["cycle"]))
            for j in js[:POR_LISTA]:
                pe.setdefault(j["url"], (j, set()))[1].add(c["id"])
            time.sleep(0.35)
    print(f"Prácticas.pe: {len(pe)} avisos en las listas")

    # Los avisos nuevos, uno por uno y sin apuro. Un tercio del tiempo como máximo para Prácticas.pe
    pendientes, tope = 0, time.monotonic() + (fin - time.monotonic()) / 3
    for u, (j, ids) in pe.items():
        k = b._clave(u)
        if k in antes and antes[k].get("completa"):
            anotar(k, {**antes[k], "deadline": j["deadline"]}, sorted(ids))
            continue
        if time.monotonic() > tope:
            pendientes += 1
            continue
        try:
            anotar(k, b._completar_practica_pe(j), sorted(ids))
        except Exception as e:
            print(f"Error leyendo {u}: {e}")
        time.sleep(0.35)
    for u in en_orden(nuevos):
        if cortado or time.monotonic() > fin:
            pendientes += 1
            continue
        time.sleep(b.PAUSA)
        try:
            job = b._abrir_computrabajo(u)
        except Exception as e:
            cortado = getattr(e, "code", 0) in (403, 429)
            pendientes += getattr(e, "code", 0) not in (404, 410)
            print(f"Error leyendo {u}: {e}")
            continue
        ids = [i for i in carreras_de(job["title"], job["completa"]) if i != "mecatronica"] if job else []
        if ids and de_entrada(job["title"], job["completa"], ids):
            anotar(b._clave(u), job, ids)
        else:
            descartados.add(b._clave(u))

    # Si un portal no respondió, lo suyo se conserva unos días
    for k, j in antes.items():
        if k not in listo and j.get("visto", "") >= limite:
            listo[k] = j
    ahora = datetime.now()
    for j in listo.values():
        if j["portal"] == "Prácticas.pe":
            j.pop("cierre", None)
        j["titulo"] = b.titulo_claro(j)
        j.update(b.para_quien(j))
        if "cierre" not in j:
            j.update(b.cierre(j))
    vivos = [j for j in listo.values() if not j.get("cierre") or j["cierre"] >= hoy]
    if not vivos:
        sys.exit("Ningún portal respondió: se queda lo anterior")
    for c in CARRERAS:
        if c["id"] == "mecatronica":
            continue
        jobs = [{**{k: j.get(k, "") for k in b.CAMPOS}, "visto": j["visto"]} for j in vivos if c["id"] in j["carreras"]]
        jobs = sorted(jobs, key=lambda j: not b._PRACTICA.search(j["title"]))[:POR_CARRERA]
        (carpeta / c["id"]).mkdir(parents=True, exist_ok=True)
        (carpeta / c["id"] / "vacantes.json").write_text(json.dumps({"fecha": ahora.strftime("%d/%m/%Y %H:%M"), "jobs": jobs}, ensure_ascii=False), encoding="utf-8")
        print(f"{c['nombre']}: {len(jobs)}")
    (carpeta / "estado.json").write_text(json.dumps({"fecha": ahora.isoformat(timespec="seconds"), "version": VERSION, "pendientes": pendientes, "descartados": sorted(descartados)}), encoding="utf-8")
    print(f"Quedan {pendientes} avisos para la siguiente vuelta")


if __name__ == "__main__":
    buscar(Path(sys.argv[1]))
