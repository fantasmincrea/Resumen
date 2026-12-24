"""Busca vacantes de prácticas en los portales. Lo usan la PC (actualizar_practicas_diario.py) y GitHub (nube_practicas.py)."""
import html
import json
import re
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import date, timedelta
from pathlib import Path

from leer_avisos import a_lineas, cierre, empresa_real, ficha, para_quien, secciones, separar, titulo_claro

avisar = print  # quien lo usa puede cambiarlo por su propio registro
# Solo esto sale: las vacantes guardadas llevan además tu correo y las rutas de tu CV
CAMPOS = ("portal", "title", "titulo", "company", "location", "cycle", "deadline", "cierre", "aprox", "quien", "tecnica", "summary", "funciones", "requisitos", "completa", "secciones", "contact", "url")

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/131.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "es-PE,es;q=0.9",
}

COMPUTRABAJO_URLS = [
    "https://pe.computrabajo.com/trabajo-de-practicante-mecatronica-en-lima",
    "https://pe.computrabajo.com/trabajo-de-practicante-automatizacion-en-lima",
]

# Avisos que elegiste tú: se agregan a los que la búsqueda encuentra cada día
ELEGIDOS = Path(__file__).resolve().parent / "avisos_elegidos.json"
DIAS_RESUMIDOS = 30  # Bumeran e Indeed no dejan comprobar si un aviso sigue abierto: sale a los 30 días de revisarlo

EMAIL_RE = re.compile(r"\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b")
PHONE_RE = re.compile(r"(?:\+?51[\s-]?)?9\d{2}[\s-]?\d{3}[\s-]?\d{3}\b")
DEADLINE_RE = re.compile(
    r"(?:fecha\s+l[ií]mite|hasta\s+el|cierre|vigente\s+hasta)\s*[:\-]?\s*([0-9]{1,2}\s+de\s+[a-zA-Z]+\s*(?:de\s+\d{4})?|[0-9]{1,2}/[0-9]{1,2}/\d{2,4})",
    re.I,
)


def _fetch(url: str, timeout: int = 14) -> str:
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", "ignore")


def _clean_text(fragment: str) -> str:
    txt = re.sub(r"<br\s*/?>", " ", fragment, flags=re.I)
    txt = re.sub(r"</p>|</li>|</div>|</h\d>", " ", txt, flags=re.I)
    txt = re.sub(r"<[^>]+>", " ", txt)
    txt = html.unescape(txt)
    return re.sub(r"\s+", " ", txt).strip()


def _leer_computrabajo(url: str, title: str, det_html: str) -> dict:
    """Los datos de un aviso de Computrabajo ya descargado."""
    # Empresa y ubicación
    m_comp = re.search(
        r'<div[^>]+class="[^"]*container[^"]*"[^>]*>.*?<h1[^>]*>.*?</h1>\s*<p[^>]*>(.*?)</p>',
        det_html,
        re.S,
    )
    comp_loc = _clean_text(m_comp.group(1)) if m_comp else ""
    parts = [p.strip() for p in re.split(r"\s*[-–]\s*", comp_loc) if p.strip()]
    company = parts[0] if parts else "Empresa en Computrabajo"
    location = parts[1] if len(parts) > 1 else "Lima, Perú"

    # Descripción completa: la ficha para buscadores o, si falta, el cuerpo del aviso
    desc_html = ficha(det_html).get("description") or ""
    if not desc_html:
        m_desc = re.search(r'<p[^>]+class="[^"]*mbB[^"]*"[^>]*>(.*?)</p>', det_html, re.S)
        desc_html = m_desc.group(1) if m_desc else ""
    if not desc_html:
        m_meta = re.search(r'<meta[^>]+name="description"[^>]+content="([^"]+)"', det_html, re.I)
        desc_html = m_meta.group(1) if m_meta else ""
    detalle = separar(desc_html)
    desc_txt = _clean_text(re.split(r"Palabras clave:", desc_html)[0])
    company = empresa_real(company, detalle["intro"])

    # Fecha límite escrita por la empresa
    m_dl = DEADLINE_RE.search(desc_txt)
    deadline = f"Cierre: {m_dl.group(1)}" if m_dl else "Sin fecha de cierre publicada"

    # Ciclo / perfil
    m_ciclo = re.search(
        r"((?:desde\s+)?(?:\d+[°º]?\s*(?:a|-|y)\s*\d+[°º]?|\b(?:5to|6to|7mo|8vo|9no|10mo|[uú]ltimos)\b)[^.]{0,75}ciclo[^.]{0,50})",
        desc_txt,
        re.I,
    )
    cycle = m_ciclo.group(1).strip() if m_ciclo else ""
    if len(cycle) > 58:
        cycle = cycle[:55] + "..."

    # Contacto si aparece correo o celular
    emails = [e for e in EMAIL_RE.findall(desc_txt) if "computrabajo" not in e.lower()]
    phones = PHONE_RE.findall(desc_txt)
    contact_parts = []
    if emails:
        contact_parts.append(f"Correo: {emails[0]}")
    if phones:
        contact_parts.append(f"Tel/WhatsApp: {phones[0]}")
    contact = " | ".join(contact_parts) if contact_parts else "Botón 'Postularme' directo en Computrabajo."

    completa = "\n".join(x for x in a_lineas(desc_html.replace("-Requerimientos-", "<br>")) if not x.startswith("Palabras clave") and x != "años de experiencia")
    summary = detalle.pop("intro")
    if not summary and not any(detalle.values()):
        summary = "Vacante vigente en Computrabajo Perú. Revisa el detalle completo en el enlace."

    return {
        "portal": "Computrabajo",
        "title": title,
        "company": company,
        "location": location,
        "cycle": cycle,
        "deadline": deadline,
        **cierre({"deadline": deadline, "portal": "Computrabajo"}, det_html),
        "summary": summary,
        **detalle,
        "completa": completa,
        "secciones": secciones(desc_html),
        "contact": contact,
        "url": url,
    }


def _extraer_computrabajo() -> list[dict]:
    resultados: list[dict] = []
    vistos: set[str] = set()

    for list_url in COMPUTRABAJO_URLS:
        try:
            list_html = _fetch(list_url)
        except Exception as e:
            avisar(f"Error leyendo {list_url}: {e}")
            continue

        links = re.findall(
            r'<a[^>]+class="[^"]*js-o-link[^"]*"[^>]+href="([^"]+)"[^>]*>(.*?)</a>',
            list_html,
            re.S,
        )

        for raw_href, raw_title in links:
            if len(resultados) >= 12:
                break
            href_clean = raw_href.split("#")[0].strip()
            full_url = (
                href_clean
                if href_clean.startswith("http")
                else f"https://pe.computrabajo.com{href_clean}"
            )
            if full_url in vistos:
                continue

            title = _clean_text(raw_title)
            low_t = title.lower()
            if not any(k in low_t for k in ("practicante", "practica", "práctica", "intern")):
                continue
            vistos.add(full_url)

            try:
                det_html = _fetch(full_url, timeout=12)
            except Exception:
                continue

            resultados.append(_leer_computrabajo(full_url, title, det_html))
            time.sleep(0.35)

    return resultados


def _leer_practica_pe(articulo: str) -> dict | None:
    """Una tarjeta de la lista de Prácticas.pe."""
    m = re.search(r'<h3.*?<a href="(https://www\.practicas\.pe/oferta-[^"]+)"[^>]*>(.*?)</a>', articulo, re.S)
    if not m:
        return None
    ls = a_lineas(articulo)
    entidad = re.search(r"Entidad:\s*</span>(.*?)</p>", articulo, re.S)
    finaliza = next((x for x in ls if x.startswith("Finaliza el")), "")
    etiquetas = [_clean_text(x) for x in re.findall(r'<div class="badge[^"]*">(.*?)</div>', articulo, re.S)]
    tipo = next((x for x in etiquetas if x in ("Preprofesional", "Profesional")), "")
    return {
        "portal": "Prácticas.pe",
        "title": re.sub(r"^Convocatoria (?:para|de)\s+", "", _clean_text(m[2])).strip(" ,"),
        "company": _clean_text(entidad[1]) if entidad else "Convocatoria publicada en portal",
        "location": re.sub(r"^Gobierno Regional del? ([^,]+),.*", r"\1", etiquetas[0]) if etiquetas and etiquetas[0] != tipo else "Perú",
        "cycle": {"Preprofesional": "Preprofesional (estudiantes)", "Profesional": "Profesional (egresados)"}.get(tipo, "Prácticas"),
        "deadline": finaliza.replace("Finaliza el", "Cierre:") or "Sin fecha de cierre publicada",
        "url": m[1],
    }


def _completar_practica_pe(job: dict) -> dict:
    d = ficha(_fetch(job["url"])).get("description") or ""
    cuerpo, _, postular = d.partition('<div class="como-postular"')
    detalle = separar(cuerpo)
    datos = [x for x in detalle.pop("intro").splitlines() if re.match(r"N[uú]mero de vacantes|Modalidad|Subvenci[oó]n", x, re.I)]
    como = " ".join(x for x in a_lineas("<div" + postular) if not re.search(r"POSTULE AQU", x))
    como = re.sub(r"^COMO POSTULAR:?\s*", "", como).replace("[email protected]", "(ver correo en el aviso)")
    completa = "\n".join(a_lineas(cuerpo) + (["Cómo postular: " + como] if como else []))
    return {**job, "summary": "\n".join(datos), **detalle, "completa": completa, "secciones": secciones(cuerpo) + ([["Cómo postular", [como]]] if como else []), "contact": como[:400] or "Ver cómo postular en el aviso."}


def _extraer_practicas_pe(maximo: int = 12) -> list[dict]:
    """Prácticas reales de las listas de Mecatrónica y Electrónica; primero las de Lima y Callao para estudiantes."""
    jobs: dict[str, dict] = {}
    for lista in ("pre-profesional-de-mecatronica-41.html", "pre-profesional-de-electronica-29.html"):
        try:
            pagina = _fetch("https://www.practicas.pe/" + lista)
        except Exception as e:
            avisar(f"Error leyendo Prácticas.pe ({lista}): {e}")
            continue
        for art in re.findall(r"<article.*?</article>", pagina, re.S):
            j = _leer_practica_pe(art)
            if j:
                jobs.setdefault(j["url"], j)
    orden = sorted(jobs.values(), key=lambda j: (not re.search(r"Lima|Callao", j["location"]), "Preprof" not in j["cycle"]))
    resultados = []
    for j in orden[:maximo]:
        try:
            resultados.append(_completar_practica_pe(j))
        except Exception as e:
            avisar(f"Error leyendo {j['url']}: {e}")
        time.sleep(0.35)
    return resultados


def _leer_convocatoria(pagina: str) -> dict:
    """Datos de una convocatoria de ConvocatoriasDeTrabajo; las funciones solo están en sus bases."""
    ls = a_lineas(pagina[max(pagina.find("<h1"), 0):])
    tras = lambda t: next((ls[i + 1] for i, x in enumerate(ls[:-1]) if x == t), "")
    cierre, puestos = tras("Finaliza el"), []
    for i, x in enumerate(ls[:-1]):
        if x.startswith("Vigente hasta:") and cierre and cierre in x + ls[i + 1] and i >= 2:
            puestos.append(f"{ls[i - 2]}: {ls[i - 1]}")
    datos = {"Contrato": tras("Tipo de contrato"), "Plazas": tras("Cantidad de plazas"), "Remuneración": tras("Remuneración")}
    return {
        "company": tras("Institución"),
        "deadline": f"Cierre: {cierre}" if cierre else "Ver fecha límite en convocatoria",
        "summary": "\n".join(f"{k}: {v}" for k, v in datos.items() if v),
        "funciones": [],
        "requisitos": list(dict.fromkeys(puestos)),
        "beneficios": [],
        "completa": "\n".join([tras("Institución"), *(f"{k}: {v}" for k, v in datos.items() if v), f"Finaliza el {cierre}", "", "Puestos y requisitos:", *dict.fromkeys(puestos), "", "Las funciones y el cronograma están en las bases, dentro del aviso."]),
        "secciones": [s for s in (
            ["Datos del puesto", [f"{k}: {v}" for k, v in datos.items() if v] + ([f"Finaliza el {cierre}"] if cierre else [])],
            ["Puestos y requisitos", list(dict.fromkeys(puestos))],
            ["Funciones y cronograma", ["Están en las bases, dentro del aviso."]],
        ) if s[1]],
    }


def _extraer_portales_convocatorias() -> list[dict]:
    resultados: list[dict] = _extraer_practicas_pe()
    base_url = "https://www.convocatoriasdetrabajo.com/"
    keywords = ("mecatr", "automatiz", "robótic", "robotic", "electr", "mantenimiento", "control")
    try:
        page_html = _fetch(base_url)
    except Exception as e:
        avisar(f"Error leyendo {base_url}: {e}")
        return resultados

    vistos: set[str] = set()
    for href, raw_txt in re.findall(r'<a[^>]+href="(https?://[^"]+)"[^>]*>(.*?)</a>', page_html, re.S):
        txt = _clean_text(raw_txt)
        low = txt.lower()
        # "ofertas-de-empleo-..." son listas por carrera, no puestos
        if "/oferta-de-empleo-" not in href or href in vistos or not 18 <= len(txt) <= 160:
            continue
        if not any(k in low for k in keywords) or not any(k in low for k in ("practic", "mecatr", "ingenier")):
            continue
        vistos.add(href)
        job = {
            "portal": "ConvocatoriasDeTrabajo",
            "title": txt,
            "company": "Convocatoria publicada en portal",
            "location": "Perú",
            "cycle": "Revisar requisitos",
            "deadline": "Ver fecha límite en convocatoria",
            "summary": "",
            "contact": "Se postula según las bases publicadas en el aviso.",
            "url": href,
        }
        try:
            job.update({k: v for k, v in _leer_convocatoria(_fetch(href)).items() if v or k not in job})
        except Exception as e:
            avisar(f"Error leyendo {href}: {e}")
        resultados.append(job)
        if len(vistos) >= 6:
            break
    return resultados


def _elegido_computrabajo(url: str) -> dict | None:
    try:
        pagina = _fetch(url)
    except Exception as e:
        avisar(f"Error leyendo {url}: {e}")
        return None
    m = re.search(r"<h1[^>]*>(.*?)</h1>", pagina, re.S)
    title = _clean_text(m[1]) if m else ""
    # Un aviso cerrado lleva a una lista: "230 Ofertas de trabajo de ..."
    if not title or re.match(r"[\d.,]*\s*Ofertas? de (?:trabajo|empleo)", title, re.I):
        return None
    return _leer_computrabajo(url, title, pagina)


def _extraer_elegidos(vistos: set[str], hoy: date) -> list[dict]:
    if not ELEGIDOS.exists():
        return []
    datos = json.loads(ELEGIDOS.read_text(encoding="utf-8"))
    with ThreadPoolExecutor(4) as ex:
        res = [j for j in ex.map(_elegido_computrabajo, [u for u in datos["computrabajo"] if u not in vistos]) if j]
    if hoy <= date.fromisoformat(datos["revisado"]) + timedelta(days=DIAS_RESUMIDOS):
        for j in datos["resumidos"]:
            partes = [["Datos del puesto", j["summary"].splitlines()], ["Requisitos", j["requisitos"]], ["Funciones", j["funciones"]], ["Qué ofrecen", j["beneficios"]]]
            partes = [p for p in partes if p[1]]
            res.append({**j, "secciones": partes, "completa": "\n".join(x for t, l in partes for x in (t + ":", *l))})
    return res


def buscar() -> list[dict]:
    jobs = _extraer_computrabajo() + _extraer_portales_convocatorias()
    if not jobs:  # sin internet: que no quede una lista solo con los guardados
        return []
    jobs += _extraer_elegidos({j["url"] for j in jobs}, date.today())
    for j in jobs:
        j["titulo"] = titulo_claro(j)  # solo para mostrar; el CV y el correo usan el nombre del aviso
        j.update(para_quien(j))
        if "cierre" not in j:
            j.update(cierre(j))
    return jobs
