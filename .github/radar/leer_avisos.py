"""Convierte el texto de un aviso de prácticas en empresa, funciones, requisitos y beneficios."""
import html
import json
import re
import unicodedata
from datetime import date

_RELLENO = r"(?:(?:cu[aá]les|ser[aá]n|son|ser[ií]an|tus|las|los|la|el|nuestros?|nuestras?|otros|otras|principales|principal|algunas|de|del|en|lo|que|qu[eé]|te|se|al|ser|parte|y|a|como|ti|para|este|puesto)\s+)*"
_CLAVES = (
    ("funciones", r"funciones|funci[oó]n principal|responsabilidades|retos|actividades|tareas|desaf[ií]os|har[aá]s"),
    ("requisitos", r"requisitos?|requerimientos|perfil|buscamos|esperamos|necesitas|necesitamos|requerimos|formaci[oó]n acad[eé]mica|competencias|habilidades|conocimientos(?=\s*:?\s*$)"),
    ("beneficios", r"beneficios|tenemos|ofrecemos|ofrece|disfrutar[aá]s|horario y lugar|condiciones|modalidad y horario|lugar de pr[aá]cticas"),
)
_TITULOS = [(k, re.compile(rf"^(?!.*\bbuscamos (?:a )?una?\b)[¿¡\s]*{_RELLENO}(?:{c})\b(?:[^:?.,;]{{0,45}}[:?]+|[^:?.,;]{{0,16}}$)\s*(.*)$", re.I)) for k, c in _CLAVES]
_VINETA = re.compile(r"^[\s\-–•·*●▪✓✔➢►]+")
_SIN_NOMBRE = re.compile(r"importante empresa|empresa del sector|confidencial|reconocida empresa|empresa en computrabajo", re.I)


def a_lineas(fragmento: str) -> list[str]:
    t = re.sub(r"<!--.*?-->|<(script|style|svg)\b.*?</\1>", "", fragmento, flags=re.S | re.I)
    t = re.sub(r"<br\s*/?>|</?(?:p|li|ul|ol|div|h\d|tr)\b[^>]*>", "\n", t, flags=re.I)
    t = html.unescape(re.sub(r"<[^>]+>", " ", t)).replace("\u200b", "")
    return [x for x in (re.sub(r"\s+", " ", l).strip() for l in t.splitlines()) if x]


def separar(fragmento: str) -> dict:
    """{"intro": texto, "funciones": [...], "requisitos": [...], "beneficios": [...]}. Lo que no reconoce queda en intro."""
    # Computrabajo pega al final una ficha: "-Requerimientos- Educación mínima: ... Palabras clave: ..."
    partes = re.split(r"-\s*Requerimientos\s*-", fragmento, maxsplit=1)
    res = {"intro": [], "funciones": [], "requisitos": [], "beneficios": []}
    actual = "intro"
    # Una pregunta en mayúsculas a mitad de renglón es otro título: "... CNC ¿QUÉ TENEMOS PARA TI?"
    for linea in a_lineas(re.sub(r"\s(?=¿[A-ZÁÉÍÓÚÑ]{2})", "\n", partes[0])):
        limpia = _VINETA.sub("", linea)
        for clave, patron in _TITULOS:
            m = patron.match(limpia)
            if m:
                actual = clave
                if m[1]:
                    res[clave].extend("- " + x for x in re.split(r"\s+-\s+(?=[A-ZÁÉÍÓÚ])", _VINETA.sub("", m[1])) if x)
                break
        else:
            res[actual].append(linea)
    for clave in ("funciones", "requisitos", "beneficios"):
        items = res[clave]
        con_guion = sum(bool(_VINETA.match(x)) for x in items) >= max(2, len(items) / 3)
        juntos: list[str] = []
        for x in items:
            if con_guion and juntos and not _VINETA.match(x):
                juntos[-1] += " " + x  # renglón cortado a la mitad
            else:
                juntos.append(_VINETA.sub("", x))
        res[clave] = [x for x in dict.fromkeys(juntos) if len(x) > 2 and not (x.endswith(":") and len(x) < 45) and not re.search(r"diversidad, equidad|sin distinci[oó]n|est[aá] prohibid", x, re.I)]
    if len(partes) > 1:
        for x in a_lineas(partes[1]):
            if re.match(r"(Educaci[oó]n m[ií]nima|Edad|Idiomas|Menos de \d|\d+ años? de exp)", x):
                res["requisitos"].append(x)
    return {**res, "intro": "\n".join(res["intro"])}


def ficha(pagina: str) -> dict:
    """Datos del aviso que la página publica para buscadores (JobPosting), o {}."""
    for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', pagina, re.S):
        try:
            d = json.loads(x, strict=False)
        except ValueError:
            continue
        for o in d.get("@graph", [d]) if isinstance(d, dict) else []:
            if isinstance(o, dict) and o.get("@type") == "JobPosting":
                return o
    return {}


def empresa_real(empresa: str, texto: str) -> str:
    """Si el portal oculta el nombre pero el aviso lo dice ("En Antalis S.A. estamos..."), usa ese."""
    if empresa and not _SIN_NOMBRE.search(empresa):
        return empresa
    m = re.search(r"\b(?:En|Somos|en|somos)\s+((?:[A-ZÁÉÍÓÚÑ][\w&.\-]*\s+){1,5}?(?:S\.?\s?A\.?\s?C\.?|S\.?A\.?|S\.?R\.?L\.?|E\.?I\.?R\.?L\.?))(?=[\s,!]|$)", texto)
    return m[1].strip() if m else empresa


def _llano(t: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", t) if not unicodedata.combining(c)).lower()


def _frase(t: str) -> str:
    t = t.strip(" :-")
    t = t.lower() if t.isupper() else t
    i = 1 if t[:1] in "¿¡" else 0
    return t[:i] + t[i:i + 1].upper() + t[i + 1:]


def secciones(fragmento: str) -> list[list]:
    """El aviso completo en orden: [[título, [puntos]], ...], con los títulos del propio aviso."""
    partes = re.split(r"-\s*Requerimientos\s*-", fragmento, maxsplit=1)
    res: list[list] = [["Sobre la empresa", []]]
    for linea in a_lineas(re.sub(r"\s(?=¿[A-ZÁÉÍÓÚÑ]{2})", "\n", partes[0])):
        limpia = _VINETA.sub("", linea)
        dato = re.match(r"(N[uú]mero de vacantes|Vacantes|Horario|Modalidad[^:]*|Contrato|Plazas|Remuneraci[oó]n|Subvenci[oó]n)\s*:\s*\S", limpia)
        m = next((m for _, p in _TITULOS if (m := p.match(limpia))), None)
        suelto = re.match(r"(?!.*\bbuscamos (?:a )?una?\b)([^:.]{3,45}):\s*$|(C[oó]mo postular)\s*:\s*(.+)$", limpia, re.I)
        if dato:
            if res[-1][0] != "Datos del puesto":
                res.append(["Datos del puesto", []])
            res[-1][1].append(limpia)
        elif m:
            res.append([_frase(limpia[: m.start(1)] if m[1] else limpia), [m[1]] if m[1] else []])
        elif suelto:
            res.append([_frase(suelto[1] or suelto[2]), [suelto[3]] if suelto[3] else []])
        else:
            res[-1][1].append(linea)
    if len(partes) > 1:
        res.append(["Otros datos", [x for x in a_lineas(partes[1]) if not x.startswith("Palabras clave") and x != "años de experiencia"]])
    unidas: dict[str, list] = {}
    for t, puntos in res:
        unidas.setdefault(t, []).extend(puntos)
    res = [[t, p] for t, p in unidas.items()]
    for s in res:
        con_guion = sum(bool(_VINETA.match(x)) for x in s[1]) >= max(2, len(s[1]) / 3)
        juntos: dict[str, str] = {}
        for x in s[1]:
            if con_guion and juntos and not _VINETA.match(x) and not x.startswith("¡"):
                juntos[list(juntos)[-1]] += " " + x
            else:
                juntos.setdefault(_llano(_VINETA.sub("", x)), _VINETA.sub("", x))
        s[1] = [x for x in juntos.values() if len(x) > 1]
    return [s for s in res if s[1]]


_GENERICO = r"(?:t[eé]cnic[oa]|(?:pre\s*-?\s*)?profesional|preprofesional|universitari[oa])"
_SIGLAS = ((r"\bNOC\b(?= \w)", "Monitoreo de Red (NOC):"), (r"\bNOC$", "Monitoreo de Red (NOC)"), (r"\bTec\.", "Técnicas"), (r"^Entrenamiento$", "Entrenamiento y Capacitación"),
           (r"^afines (?:de |a )?(\S+)$", r"\1 y afines"), (r"^Mec[aá]nic[oa](?:/[oa]|\([oa]\))?(?!\w)", "Mecánica"), (r"^Electr[oó]nico(?:/a|\(a\))?(?!\w)", "Electrónica"), (r"^(?:El[eé]ctrico|Electricista)(?:/a|\(a\))?(?!\w)", "Electricidad"))


def titulo_claro(job: dict) -> str:
    """"Pasante" -> "Pasante de Mantenimiento de maquinaria pesada". El tema sale siempre del propio aviso."""
    original = job.get("title", "").strip()
    t = re.sub(r"\s+-\s+Convocatoria\b.*$", "", re.split(r"\s+/\s+", original)[0], flags=re.I)
    m = re.match(r"(.+?) requiere (?:\d+ )?T[eé]cnicos? (.+)$", t)
    if m:
        return "Técnico " + m[2]
    m = re.match(rf"(Practicante|Pasante)\b((?:\s+{_GENERICO})*)\s*(?:(?:de|en|para)\s+)?(.*)$", t, re.I)
    if not m:
        return original[:1].upper() + original[1:]
    # "Practicante egresado de X": que sea para egresados ya sale en su etiqueta; el título dice de qué es
    tema = re.sub(r"^egresad[oa]s?(?:/[oa]s?|\([oa]s?\))?\s+(?:(?:de|en)\s+)?(?=\w)", "", m[3], flags=re.I)
    tema = re.sub(r"\s+egresad[oa]s?\b.*$", "", tema, flags=re.I).strip()
    for a, b in _SIGLAS:
        tema = re.sub(a, b, tema, flags=re.I)
    req = "\n".join(job.get("requisitos") or [])
    todo = "\n".join([job.get("summary", ""), req, *(job.get("funciones") or [])])
    solo_lugar = tema.startswith("/")  # "Practicante Profesional/Lurin"
    if solo_lugar or _llano(tema) == "ingenieria":
        ramas = list(dict.fromkeys(re.findall(r"[Ii]ngenier[ií]a (?!y |de )(\w+)", req)))[:2]
        tema = "" if solo_lugar and not ramas else "Ingeniería " + " o ".join(ramas) if ramas else tema
    elif _llano(tema) == "mecanica" and re.search(r"mec[aá]nica automotriz", req, re.I):
        tema = "Mecánica Automotriz"
    elif not tema:
        a = re.search(r"\b[aá]rea de ((?:[A-ZÁÉÍÓÚÑ][\wáéíóúñÁÉÍÓÚÑ]+\s?)+)", todo) or re.search(r"conocimientos?(?: b[aá]sicos)? (?:en|de) (mantenimiento de [^.,(\n]+)", req, re.I)
        carreras = re.search(r"carreras?(?: (?:t[eé]cnicas?|profesionales|universitarias?))? de ([^.(\n]+)", req, re.I)
        if a:
            tema = a[1].strip()
        elif carreras:
            tema = " o ".join(x.strip() for x in re.split(r",| y/o | o | y ", carreras[1])[:2] if x.strip())
    if not tema:
        return original
    tildes = {_llano(w): w for w in re.findall(r"\w{5,}", todo) if _llano(w) != w.lower()}
    def tilde(m):
        w = m[0] if not (m[0].isupper() and len(m[0]) > 4) else m[0].capitalize()
        c = tildes.get(w.lower())
        return (c.capitalize() if w[0].isupper() else c.lower()) if c else w
    tema = re.sub(r"\bY\b", "y", re.sub(r"\w{3,}", tilde, tema))
    tema = re.sub(r"- d[ií]a$", "- Turno día", tema, flags=re.I)
    return f"{m[1].capitalize()} de {tema[0].upper()}{tema[1:]}"


_MESES = ("ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "se", "oct", "nov", "dic")


def fecha_iso(texto: str, hoy: date | None = None) -> str:
    """"26/12/2026", "28 dic 2026" o "26 de diciembre" -> "2026-12-26"; "" si no hay una fecha válida."""
    hoy = hoy or date.today()
    m = re.search(r"\b(\d{1,2})\s*[/.-]\s*(\d{1,2})(?:\s*[/.-]\s*(\d{4}|\d{2}))?\b", texto or "")
    if m:
        dia, mes = int(m[1]), int(m[2])
    else:
        m = re.search(r"\b(\d{1,2})\s+(?:de\s+)?(ene|feb|mar|abr|may|jun|jul|ago|sep?t?|oct|nov|dic)[a-z]*\.?(?:\s+(?:del?\s+)?(\d{4}))?", texto or "", re.I)
        if not m:
            return ""
        dia, mes = int(m[1]), next(i for i, x in enumerate(_MESES, 1) if m[2].lower().startswith(x))
    anio = int(m[3]) if m[3] else hoy.year
    anio += 2000 if anio < 100 else 0
    try:
        f = date(anio, mes, dia)
        if not m[3] and (hoy - f).days > 60:  # "15 de enero" leído en diciembre es del año que viene
            f = date(anio + 1, mes, dia)
    except ValueError:
        return ""
    return f.isoformat()


def cierre(job: dict, pagina: str = "") -> dict:
    """Fecha hasta la que se puede postular. aprox: la empresa no la da y es el día en que Computrabajo retira el aviso."""
    dice = job.get("deadline", "")
    f = fecha_iso(dice) if dice.startswith("Cierre") else ""
    if f:
        return {"cierre": f, "aprox": False}
    # Prácticas.pe también trae validThrough, pero lo mueve cada día: no es un cierre real
    retiro = (ficha(pagina).get("validThrough") or "")[:10] if job.get("portal") == "Computrabajo" else ""
    return {"cierre": retiro if re.fullmatch(r"\d{4}-\d\d-\d\d", retiro) else "", "aprox": bool(retiro)}


_ESTUDIA = re.compile(r"\bestudiantes?\b|\bciclos?\b|\bcursando\b|\ben curso\b", re.I)
_EGRESO = re.compile(r"\begresad|\bbachiller\b", re.I)


def para_quien(job: dict) -> dict:
    """quien: "estudiantes", "ambos", "egresados", "titulados" o "" si el aviso no lo dice; tecnica: solo nombra carrera técnica."""
    lineas = [job.get("title", ""), *job.get("summary", "").splitlines(), *(job.get("requisitos") or [])]
    claves = [x for x in lineas if _ESTUDIA.search(x) or _EGRESO.search(x) or re.search(r"\btitulad", x, re.I)]
    texto = "\n".join(claves)
    estudia, egreso = bool(_ESTUDIA.search(texto)), bool(_EGRESO.search(texto))
    if not claves:  # por ley, preprofesional es para estudiantes y profesional para egresados
        nombre = _llano("\n".join(lineas[:1] + job.get("summary", "").splitlines()))
        estudia = bool(re.search(r"\bpre\s*-?\s*profesional|\bpre y profesional", nombre))
        egreso = bool(re.search(r"(?<!pre )(?<!pre-)\bpracticante (?:tecnico )?profesional|\bpre y profesional", nombre))
    quien = "ambos" if estudia and egreso else "estudiantes" if estudia else "egresados" if egreso else "titulados" if claves else ""
    return {"quien": quien, "tecnica": bool(re.search(r"\bt[eé]cnic[oa]s?\b", "\n".join(claves), re.I)) and not re.search(r"universi|ingenier|\bIng\.", texto, re.I)}
