// ---------- Qué pide cada aviso y cuáles van mejor contigo. Lo usan la página y el aviso diario (node mejores.js vacantes.json) ----------
const SABERES = ["PLC", "TIA Portal", "SCADA", "HMI", "AutoCAD", "Inventor", "SolidWorks", "Fusion 360", "Revit", "EPLAN", "CADe SIMU", "MATLAB", "Simulink", "LabVIEW", "Python", "C++", "Java", "JavaScript", "SQL", "Power BI", "Excel", "Office", "Arduino", "ESP32", "Raspberry Pi", "ROS", "OpenCV", "Proteus", "Altium", "KiCad", "Variadores de frecuencia", "Tableros eléctricos", "Neumática", "Hidráulica", "Instrumentación", "Mantenimiento", "Soldadura", "SAP", "Git", "Linux", "P&ID", "CODESYS", "Factory I/O", "Inglés"];
const normal = t => String(t || "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();
const palabra = s => new RegExp("(^|[^a-z0-9])" + normal(s).replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "($|[^a-z0-9+#])");
const tiene = (texto, s) => palabra(s).test(normal(texto));
// Los oficios solo cuentan si están en los requisitos: en el resto del aviso suelen ser el nombre del área
const OFICIOS = ["Variadores de frecuencia", "Tableros eléctricos", "Neumática", "Hidráulica", "Instrumentación", "Mantenimiento", "Soldadura"];
const PIDEN = [...SABERES, "Word", "PowerPoint", "Power Query", "Power Apps", "MS Project", "Primavera P6", "Minitab", "Bizagi", "Visio", "VBA", "S10", "Civil 3D", "CNC", "5S", "Six Sigma", "ISO 9001", "ISO 45001", "ERP", "CCNA", "Azure", "AWS", "Docker", "PHP", "Tableau"].map(s => ({ s, r: palabra(s), oficio: OFICIOS.includes(s) }))
  .concat([{ s: "Lectura de planos", r: /(lectura|interpreta\w*|elabora\w*|leer) (de |e interpretacion de |y )?[^.;\n]{0,15}planos/ }, { s: "Licencia de conducir", r: /licencia de conducir|\bbrevete\b/ }]);
PIDEN.find(p => p.s === "Office").r = /(microsoft|\bms|paquete|ofimatica|suite|manejo( de)?|dominio( de)?) office/;  // "back office" es otra cosa
PIDEN.find(p => p.s === "Primavera P6").r = /primavera( p6)?\b/;
const VALE = { Office: ["Excel", "Word", "PowerPoint"], Word: ["Office"], PowerPoint: ["Office"], Excel: ["Office"], Simulink: ["MATLAB"], HMI: ["SCADA"], "Lectura de planos": ["AutoCAD", "Inventor", "SolidWorks", "planos"], "TIA Portal": ["Siemens TIA"] };
const guardado = new WeakMap();
function pideDe(x) {
  if (guardado.has(x)) return guardado.get(x);
  const req = normal((x.requisitos || []).join("\n")), todo = normal([x.title, x.summary, ...(x.funciones || []), x.completa].join("\n")) + "\n" + req;
  const l = PIDEN.filter(p => p.r.test(p.oficio ? req : todo)).map(({ s }) => {
    const n = todo.match(new RegExp(normal(s).replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "[^.;,\\n]{0,22}\\b(basico|intermedio|avanzado)"));
    return { s, nivel: n ? { basico: "básico", intermedio: "intermedio", avanzado: "avanzado" }[n[1]] : "" };
  });
  const r = { l, todo };
  guardado.set(x, r);
  return r;
}
const conNivel = p => p.s + (p.nivel ? ` (${p.nivel})` : "");
function comparar(x, mio) {
  const m = normal(mio), si = s => palabra(s).test(m), l = pideDe(x).l, sabe = p => si(p.s) || (VALE[p.s] || []).some(si);
  return { tienes: l.filter(sabe), faltan: l.filter(p => !sabe(p)) };
}
// Palabras del título que van con cada carrera
const CARRERAS = [[/mecatron/, /automatiz|mecatr|control (de procesos|industrial|automatico)|robot|electr|instrument|manten|mecanic|\bplc\b|scada/], [/electron|telecom/, /electr|telecom|redes|instrument|automatiz|control|manten/], [/electric/, /electr|manten|proyecto|energ/], [/mecanic/, /mecanic|manten|disen|manufactura|produccion|proyecto/],
  [/sistemas|software|computacion|informatic/, /sistema|software|datos|\bti\b|program|desarroll|soporte|\bia\b/], [/industrial/, /produccion|calidad|proceso|logistic|operacion|mejora|planea|planif|manten|seguridad/], [/civil/, /civil|obra|metrado|costos|proyecto|estructur/]];
function puntaje(x, yo, hoy) {
  if (x.cierre && x.cierre < hoy) return -99;
  const { tienes, faltan } = comparar(x, [yo.saberes, yo.texto].join("\n")), soy = normal(yo.soy), t = normal(x.titulo + " " + x.title), c = CARRERAS.find(([r]) => r.test(soy)), acabo = /egresad|bachiller|titulad/.test(soy);
  let n = Math.min(tienes.length, 5) * 2 - Math.min(faltan.length, 4);
  if (c && c[1].test(t)) n += 5;
  if (c && c[0].test(pideDe(x).todo)) n += 4;
  if (x.quien === "ambos") n += 4; else if (x.quien === "estudiantes") n += acabo ? -4 : 4; else if (x.quien) n += acabo ? 4 : -7;
  if (x.tecnica) n -= 4;
  // Prácticas profesionales son para egresados; las preprofesionales, para estudiantes
  if (!acabo && /practica\w* profesional/.test(t) && x.quien !== "ambos" && x.quien !== "estudiantes") n -= 4;
  if (!acabo && /^(tecnico|operario|operador|auxiliar|supervisor|ingeniero|jefe|coordinador|soldador|chofer)/.test(normal(x.titulo || x.title))) n -= 5;
  if (/confidencial|importante empresa|empresa del sector|convocatoria publicada/i.test(x.company)) n--;
  return n;
}
function mejores(jobs, yo, hoy, fuera = () => false, cuantas = 3) {
  const casas = new Set();
  return jobs.filter(x => !fuera(x)).map(x => [puntaje(x, yo, hoy), x]).filter(([n]) => n >= 6).sort((a, b) => b[0] - a[0] || String(a[1].cierre || "9").localeCompare(b[1].cierre || "9"))
    .filter(([, x]) => { const k = normal(x.company); if (casas.has(k)) return false; casas.add(k); return true; }).slice(0, cuantas).map(([, x]) => x);
}
if (typeof process !== "undefined" && process.env && process.env.RADAR_YO) {
  const { jobs, vistos, hoy } = JSON.parse(require("fs").readFileSync(process.argv[2], "utf8")), yo = JSON.parse(process.env.RADAR_YO), ya = new Set(vistos);
  console.log(JSON.stringify(mejores(jobs, yo, hoy, x => ya.has(x.url)).map(x => ({ url: x.url, puesto: x.titulo || x.title, empresa: x.company, cierre: x.cierre, faltan: comparar(x, [yo.saberes, yo.texto].join("\n")).faltan.map(p => p.s) }))));
}
