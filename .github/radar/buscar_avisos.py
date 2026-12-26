"""Busca vacantes de prácticas en los portales. Lo usan la PC (actualizar_practicas_diario.py) y GitHub (nube_practicas.py)."""
import html
import json
import re
import time
import urllib.parse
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

# "practicante" trae todas las prácticas de Lima; las demás, puestos técnicos de entrada
BUSQUEDAS = ("practicante", "tecnico-mecatronica", "tecnico-plc", "tecnico-mantenimiento-junior", "automatizacion-industrial")
LISTAS_PRACTICAS_PE = tuple(f"pre-profesional-de-{x}.html" for x in ("mecatronica-41", "electronica-29", "ingenieria-mecanica-40", "ingenieria-electrica-111"))
# Computrabajo corta el acceso (403) si se le pide mucho seguido: un aviso cada PAUSA segundos,
# y lo que no alcance en SEGUNDOS_LECTURA queda para la siguiente búsqueda
PAUSA = 1.2
SEGUNDOS_LECTURA = 1200
DIAS_SIN_CONFIRMAR = 5  # si el portal no responde, sus avisos se conservan estos días
# Avisos leídos que no son del área: se recuerdan para no volver a leerlos cada día
DESCARTADOS: set[str] = set()

_PRACTICA = re.compile(r"pr[aá]ctica|\bintern\b|pasante|trainee|aprendi[zc]", re.I)
_AREA = re.compile(r"mecatr|electr[oó]nic|electromec|mec[aá]nic|el[eé]ctric|electricista|automatiz|instrumentaci|mantenimiento|rob[oó]tic|\bplc\b|\bcnc\b|\btorn[oe]|soldad|refriger|metalmec|metrolog|biom[eé]dic|maquinaria", re.I)
_CARRERA = re.compile(r"mecatr[oó]nic|electr[oó]nica|electromec[aá]nic|mec[aá]nica|el[eé]ctrica|electricidad|automatizaci[oó]n industrial|instrumentaci[oó]n", re.I)
_CARRERA_DE = re.compile(r"(?:ingenier[ií]a|\bing\.|t[eé]cnic[oa]s?|carreras?|estudiantes?|egresad\w*|bachiller)[^\n]{0,160}", re.I)
_OTRO_PUESTO = re.compile(r"senior|s[eé]nior|\bsr\b|\bjefe|supervis|coordinador|gerente|docente|instructor|profesor|vendedor|asesor|chofer|conductor", re.I)
_AJENO = re.compile(r"administra|contab|marketing|legal|derecho|recursos humanos|\brr\.?hh|n[oó]mina|planilla|psicol|comunicaci|audiovisual|dise[nñ]o gr[aá]fic|enfermer|farmac|nutrici|tesorer|cobranza|cr[eé]dito|finanz|factura|venta|comercial|selecci[oó]n|bienestar|arquitect|turismo|gastronom|cocina|educaci|social|auditor|tribut|comercio exterior|community|publicidad|atenci[oó]n al cliente|ssoma", re.I)
_ENTRADA = re.compile(r"junior|\bjr\b|sin experiencia|(?:no (?:se )?requiere|con o sin) experiencia|egresad|estudiante", re.I)


def interesa(titulo: str) -> bool:
    """Por el título, si vale la pena abrir el aviso."""
    # Una práctica con título general ("Practicante profesional") puede ser del área: se abre
    if _PRACTICA.search(titulo) and not _AREA.search(titulo):
        return not _AJENO.search(titulo)
    return bool(_AREA.search(titulo)) and not _OTRO_PUESTO.search(titulo)


_PIDE = re.compile(r"(?:ingenier[ií]a|\bing\.|carreras?|estudiantes?|egresad\w*|bachiller|titulad\w*|formaci[oó]n|t[eé]cnic[oa]s? (?:en|de)|profesional(?:es)? (?:en|de))[^\n]{0,160}", re.I)
_AFIN = re.compile(_CARRERA.pattern + r"|mec[aá]nic|electricista|electrot[eé]cnic|el[eé]ctric|electromec|mantenimiento|refrigeraci|soldad|biom[eé]dic|automotriz|metalmec|cualquier carrera|carreras? (?:t[eé]cnicas?|de ingenier[ií]a)", re.I)
_OTRA = re.compile(r"sistemas|software|inform[aá]tica|computaci[oó]n|ciencia de datos|administraci[oó]n|contabilidad|econom[ií]a|finanzas|marketing|publicidad|psicolog|derecho|comunicaci[oó]n|dise[nñ]o gr[aá]fico|\bcivil\b|arquitectura|qu[ií]mic|ambiental|enfermer|estad[ií]stic|negocios|log[ií]stica|\bindustrial\b|empresarial|minas|geolog|alimentari|textil", re.I)


def pide_otra_carrera(job: dict) -> bool:
    """El aviso nombra las carreras que acepta y ninguna es de esta área: «Asistente de Automatización» para Ingeniería de Sistemas."""
    texto = "\n".join([job.get("titulo") or "", *(job.get("requisitos") or []), job.get("completa") or ""])
    pide = _PIDE.findall(texto)
    if any(_AFIN.search(p) for p in pide):
        return False
    otras = {o.lower() for p in pide for o in _OTRA.findall(p)}
    # «Industrial o afines» en producción o mantenimiento sí puede ser para mecatrónica
    if otras <= {"industrial", "empresarial"} and re.search(r"afin", texto, re.I) and re.search(r"producci|manten|proceso|planta", job["title"], re.I):
        return False
    return bool(otras)


def es_del_area(title: str, texto: str) -> bool:
    """Prácticas de mecatrónica, electrónica, mecánica, electricidad y afines, y puestos técnicos que no piden 2 años o más."""
    if _PRACTICA.search(title):
        return bool(_AREA.search(title)) or any(_CARRERA.search(m) for m in _CARRERA_DE.findall(texto))
    if _OTRO_PUESTO.search(title) or not _AREA.search(title):
        return False
    anios = [int(a) for a in re.findall(r"\b(\d{1,2})\s*(?:\(\w+\)\s*)?(?:a\s*\d+\s*)?años?\s*(?:\w+\s+){0,2}experiencia", texto, re.I)]
    anios += [int(a) for a in re.findall(r"experiencia[^.\n]{0,40}?\b(\d{1,2})\s*(?:\(\w+\)\s*)?años?", texto, re.I)]
    return max(anios, default=0) < 2 and bool(_ENTRADA.search(title + "\n" + texto))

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


def _pagina_computrabajo(busqueda: str, n: int = 1) -> tuple[int, dict[str, str]]:
    """Total de avisos de la búsqueda y los de esta página: enlace -> título."""
    pagina = _fetch(f"https://pe.computrabajo.com/trabajo-de-{busqueda}-en-lima" + (f"?p={n}" if n > 1 else ""))
    total = re.search(r"<h1[^>]*>\s*(?:<[^>]+>\s*)*([\d.,]+)", pagina)
    links = re.findall(r'<a[^>]+class="[^"]*js-o-link[^"]*"[^>]+href="([^"]+)"[^>]*>(.*?)</a>', pagina, re.S)
    vistos = {}
    for href, titulo in links:
        href = urllib.parse.quote(html.unescape(href).split("#")[0].strip(), safe="/:%")
        vistos[href if href.startswith("http") else "https://pe.computrabajo.com" + href] = _clean_text(titulo)
    return int(re.sub(r"\D", "", total[1])) if total else 0, vistos


def _clave(url: str) -> str:
    """El código del aviso: el resto del enlace puede cambiar."""
    return url.rstrip("/").rsplit("-", 1)[-1][:16]


def _extraer_computrabajo(previos: dict[str, dict], elegidos: list[str]) -> list[dict]:
    """Todos los avisos del área, sin máximo. Los que ya se conocen no se vuelven a leer."""
    lista: dict[str, str] = {}

    conocidos = {_clave(u): j for u, j in previos.items() if j.get("portal") == "Computrabajo"}
    cortado = False

    def leer(busqueda_n):
        nonlocal cortado
        if cortado:
            return 0, {}
        try:
            return _pagina_computrabajo(*busqueda_n)
        except Exception as e:
            cortado = cortado or getattr(e, "code", 0) in (403, 429)
            avisar(f"Error leyendo Computrabajo {busqueda_n}: {e}")
            return 0, {}

    with ThreadPoolExecutor(3) as ex:
        primeras = list(ex.map(leer, [(q, 1) for q in BUSQUEDAS]))
        resto = [(q, n) for q, (total, _) in zip(BUSQUEDAS, primeras) for n in range(2, (total + 19) // 20 + 1)]
        for _, links in [*primeras, *ex.map(leer, resto)]:
            lista.update(links)
    hoy = date.today().isoformat()
    limite = (date.today() - timedelta(days=DIAS_SIN_CONFIRMAR)).isoformat()
    for j in conocidos.values():
        j.setdefault("visto", hoy)
    if not lista:
        return [j for j in conocidos.values() if j["visto"] >= limite]

    en_lista = {_clave(u) for u in lista}
    fijos = {_clave(u) for u in elegidos}
    if not cortado:
        DESCARTADOS.intersection_update(en_lista)
    res = [{**conocidos[_clave(u)], "visto": hoy} for u in lista if _clave(u) in conocidos]
    por_leer = [u for u, t in lista.items() if _clave(u) not in conocidos and _clave(u) not in DESCARTADOS and (interesa(t) or _clave(u) in fijos)]
    por_leer.sort(key=lambda u: (_clave(u) not in fijos, not _PRACTICA.search(lista[u]), not _AREA.search(lista[u])))
    # Conocidos o elegidos que hoy no salieron en las listas: se entra a ver si siguen abiertos
    por_leer = [u for u in dict.fromkeys([*(u for u, j in previos.items() if j.get("portal") == "Computrabajo"), *elegidos]) if _clave(u) not in en_lista] + por_leer

    pendientes = 0
    fin = time.monotonic() + SEGUNDOS_LECTURA

    def abrir(url):
        nonlocal cortado, pendientes
        clave = _clave(url)
        if cortado or time.monotonic() > fin:
            pendientes += 1
            return conocidos.get(clave)
        time.sleep(PAUSA)
        try:
            job = _abrir_computrabajo(url)
        except Exception as e:
            if getattr(e, "code", 0) in (404, 410):
                return None
            cortado = getattr(e, "code", 0) in (403, 429)
            pendientes += 1
            avisar(f"Error leyendo {url}: {e}")
            return conocidos.get(clave)
        if job and clave not in fijos and clave not in conocidos and (not es_del_area(job["title"], job["completa"]) or pide_otra_carrera(job)):
            DESCARTADOS.add(clave)
            return None
        return job and {**job, "visto": hoy}

    res += [j for j in map(abrir, por_leer) if j]
    if pendientes:
        avisar(f"Computrabajo: {pendientes} avisos quedan para la siguiente búsqueda")
    unicos = {_clave(j["url"]): j for j in res if j["visto"] >= limite and (not j.get("cierre") or j["cierre"] >= hoy)}
    return list(unicos.values())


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


def _extraer_practicas_pe(previos: dict[str, dict]) -> list[dict]:
    """Prácticas reales de las listas de Mecatrónica y Electrónica; primero las de Lima y Callao para estudiantes."""
    jobs: dict[str, dict] = {}
    for lista in LISTAS_PRACTICAS_PE:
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
    for j in orden:
        antes = previos.get(j["url"])
        if antes and antes.get("completa"):
            resultados.append({**antes, "deadline": j["deadline"]})
            continue
        try:
            resultados.append(_completar_practica_pe(j))
        except Exception as e:
            avisar(f"Error leyendo {j['url']}: {e}")
        time.sleep(0.35)
    for j in resultados:
        j.pop("cierre", None)  # se calcula de nuevo con la fecha de hoy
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


def _extraer_portales_convocatorias(previos: dict[str, dict]) -> list[dict]:
    resultados: list[dict] = _extraer_practicas_pe(previos)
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
    return resultados


def _abrir_computrabajo(url: str) -> dict | None:
    """None si el aviso ya cerró."""
    pagina = _fetch(url)
    m = re.search(r"<h1[^>]*>(.*?)</h1>", pagina, re.S)
    title = _clean_text(m[1]) if m else ""
    # Un aviso cerrado lleva a una lista: "230 Ofertas de trabajo de ..."
    if not title or re.match(r"[\d.,]*\s*Ofertas? de (?:trabajo|empleo)", title, re.I):
        return None
    return _leer_computrabajo(url, title, pagina)


def leer_elegidos() -> dict:
    return json.loads(ELEGIDOS.read_text(encoding="utf-8")) if ELEGIDOS.exists() else {"computrabajo": [], "resumidos": []}


def _resumidos(datos: dict, hoy: date) -> list[dict]:
    """Bumeran e Indeed: los lee Claude en el navegador; "visto" es la última vez que seguían publicados."""
    res = []
    for j in datos["resumidos"]:
        if hoy > date.fromisoformat(j["visto"]) + timedelta(days=DIAS_RESUMIDOS):
            continue
        partes = [["Datos del puesto", j["summary"].splitlines()], ["Requisitos", j["requisitos"]], ["Funciones", j["funciones"]], ["Qué ofrecen", j["beneficios"]]]
        partes = [p for p in partes if p[1]]
        res.append({**{k: v for k, v in j.items() if k != "visto"}, "secciones": partes, "completa": "\n".join(x for t, l in partes for x in (t + ":", *l))})
    return res


def buscar(previos: list[dict] | None = None) -> list[dict]:
    """previos: la lista de la última vez, para leer solo lo nuevo."""
    antes = {j["url"]: j for j in previos or [] if j.get("url")}
    datos = leer_elegidos()
    jobs = _extraer_computrabajo(antes, datos["computrabajo"]) + _extraer_portales_convocatorias(antes)
    if not jobs:  # sin internet: que no quede una lista solo con los guardados
        return []
    jobs += _resumidos(datos, date.today())
    fijos = {_clave(u) for u in datos["computrabajo"]}
    ajenos = [j for j in jobs if _clave(j["url"]) not in fijos and pide_otra_carrera(j)]
    DESCARTADOS.update(_clave(j["url"]) for j in ajenos if j["portal"] == "Computrabajo")
    jobs = [j for j in jobs if j not in ajenos]
    for j in jobs:
        j["titulo"] = titulo_claro(j)  # solo para mostrar; el CV y el correo usan el nombre del aviso
        j.update(para_quien(j))
        if "cierre" not in j:
            j.update(cierre(j))
    return jobs
