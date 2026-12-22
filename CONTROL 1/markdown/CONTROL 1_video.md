# CONTROL 1 - Metodología de Diseño Conceptual: Búsqueda Sistemática de Soluciones, Matriz Morfológica y Evaluación Multicriterio (VDI 2225 y Costo-Beneficio)

- **Curso:** Ingeniería de Control 1 / Diseño de Sistemas Mecánicos (MC56)
- **Docente:** Mag. Ing. Sergio Gonzales Lecaros
- **Clase:** video
- **Tema central:** Metodología sistemática de diseño conceptual de ingeniería: generación de conceptos de solución mediante la matriz morfológica, clasificación de métodos de búsqueda (convencionales, intuitivos y discursivos), análisis de confiabilidad en cadenas cinemáticas y evaluación multicriterio rigurosa de alternativas mediante la norma alemana VDI 2225 y el método de suma ponderada (costo-beneficio).
- **Duración de grabación:** 164.1 min (~164 min de clase efectiva)

---

## 1. Resumen Ejecutivo y Objetivos de la Sesión

> **Vocabulario base:**
> - **Estructura de funciones:** Red estructurada de bloques de caja negra de un solo paso que describen las transformaciones de flujos de materia, energía y señales sin prejuzgar la tecnología física.
> - **Matriz morfológica (Zwicky):** Arreglo matricial bidimensional donde las filas representan funciones parciales del sistema y las columnas enumeran principios de solución física mutuamente alternativos.
> - **Concepto de solución:** Combinación integral de un principio de solución física por cada función elemental, que constituye la arquitectura global de una máquina realizable.
> - **VDI 2225:** Estándar de la Asociación de Ingenieros Alemanes (*Verein Deutscher Ingenieure*) para el diseño conceptual e ingeniería de valor mediante evaluación desacoplada técnica y económica.

El objetivo central de la ingeniería de sistemas mecatrónicos en su fase preliminar consiste en resolver problemas de diseño abiertos (*open-ended engineering problems*), donde los requerimientos de partida imponen objetivos y restricciones, pero no determinan la arquitectura tecnológica final. 

```
                                  ESPACIO DE DISEÑO
Lista de              Estructura de            Matriz              Conceptos de Solución
Requerimientos  ===>  Funciones        ===>    Morfológica  ===>   (Combinación sistemática:
(Límites físicos      (Flujos M, E, S          (Opciones por       $N = \prod n_i \sim 10^6$
 y normativas)         y desechos)              subfunción)         máquinas posibles)
```

La sesión aborda:
1. **La transición metodológica** desde la lista de requerimientos y la estructura funcional hacia la matriz morfológica.
2. **Los métodos de generación de soluciones técnicas:** categorizados en convencionales (vigilancia tecnológica, patentes, catálogos industriales y biónica/biomimética), intuitivos grupales (Brainstorming, Método 6-3-5, Galería, Delphi y Sinéctica) y discursivos (análisis fenomenológico por leyes físicas y matrices de clasificación multifunción).
3. **El impacto de la complejidad mecánica en la confiabilidad del sistema:** demostración matemática del decremento de supervivencia según la regla de producto de probabilidades para componentes en serie.
4. **La filtración y evaluación formal de conceptos de solución:** contraste metodológico entre la norma VDI 2225 (evaluación horizontal no ponderada en escala de 0 a 4) y el método de Costo-Beneficio / Suma Ponderada (jerarquía en árbol de objetivos en escala de 0 a 10), estableciendo criterios de desempate basados en el perfil de varianza de puntuaciones (minimización de riesgo técnico).



![Carátula oficial de la Unidad 1: Definición del proyecto, estructura de funciones y conceptos de solución.](imagenes/CONTROL 1_video_CAP_01_800s.jpg)



---

## 2. Desarrollo Teórico, Arquitecturas y Fundamento Físico/Matemático

### 2.1. Arquitectura de la Matriz Morfológica y Espacio de Soluciones

> **Intuición en palabras simples:**
> Imagina un menú donde debes elegir obligatoriamente una entrada, un plato de fondo y un postre. Si tienes 4 entradas, 5 platos y 3 postres, puedes armar $4 \times 5 \times 3 = 60$ almuerzos distintos. En ingeniería, cada fila es una función imprescindible de la máquina (ej. cortar, mover, sensar) y cada columna es una tecnología que la resuelve. Al trazar una línea que conecte una opción por fila, nace una máquina completa inédita.

En el marco del diseño sistemático (metodología Pahl & Beitz), una máquina compleja se atomiza en $m$ subfunciones elementales $F_1, F_2, \dots, F_m$. Para cada subfunción $F_i$, el equipo de diseño determina $n_i$ principios de solución técnica $S_{i,j}$ (donde $j = 1, \dots, n_i$).

El número total de máquinas posibles en el espacio combinatorio formal $N_t$ viene dado por el producto cartesiano:

$$N_t = \prod_{i=1}^{m} n_i$$

donde:
- $N_t$ es el número total de conceptos de solución teóricamente combinables [adimensional].
- $m$ es el número total de subfunciones identificadas en el diagrama de funciones [adimensional].
- $n_i$ es el número de alternativas tecnológicas viables encontradas para la subfunción $i$-ésima [adimensional].

**`Lectura:`** El espacio combinatorio crece de forma exponencial con el número de funciones y soluciones tecnológicas exploradas, produciendo típicamente entre $10^4$ y $10^7$ arquitecturas de máquina potenciales para un sistema mecatrónico típico de 5 a 10 subfunciones.

> **Cuidado en examen / laboratorio:**
> En la matriz morfológica está terminantemente prohibido utilizar bloques opacos o cajas negras (ej. colocar un rectángulo que diga *"reductor de velocidad"*). Es obligatorio que el esquema muestre la cinemática interna del mecanismo mediante corte o dibujo isométrico conceptual (engranajes helicoidales, tornillo sinfín-corona, tren epicicloidal, etc.). Tampoco es válido dibujar un componente desarticulado (un solo engranaje no es un reductor). Se permite la generación asistida por Inteligencia Artificial (IA), siempre que la imagen describa con rigor y precisión la factibilidad física e interna del ensamblaje.



![Estructura de esquemas de clasificación y matriz morfológica según Pahl & Beitz.](imagenes/CONTROL 1_video_CAP_06_4625s.jpg)



---

### 2.2. Métodos Convencionales de Búsqueda de Información y Vigilancia Tecnológica

Los métodos convencionales se fundamentan en el relevamiento estructurado del estado del arte y de la técnica comercial:

1. **Literatura científica vs. Catálogos industriales de competidores:**
   - Los libros de texto presentan información técnica consolidada con desfase temporal de varios años.
   - Los artículos de investigación (*papers*) abordan tecnologías en niveles bajos a medios de madurez tecnológica (*Technology Readiness Level*, $\text{TRL} \le 4$). No son aptos para máquinas que deben competir comercialmente de inmediato.
   - Las publicaciones comerciales, manuales de fabricantes y catálogos de componentes industriales reflejan el estado real de la competencia (incluyendo restricciones normativas como directivas ambientales RoHS, compatibilidad electromagnética EMC y estándares de protección IP/NEMA).



![Búsqueda avanzada en catálogo industrial web de módulos PLC, evidenciando filtros por opciones ambientales (RoHS) y especificaciones normativas.](imagenes/CONTROL 1_video_CAP_02_1550s.jpg)





![Panorama de métodos convencionales: manuales de ingeniería (Machinery's Handbook), catálogos de componentes (SKF) y patentes industriales.](imagenes/CONTROL 1_video_CAP_03_1700s.jpg)



2. **Exploración estratégica de patentes industriales:**
   - La información patentada constituye material inédito de libre consulta que no indexa directamente en motores genéricos de búsqueda web.
   - Los fabricantes suelen enmascarar mecanismos motrices y transmisiones dentro de carcasas herméticas en sus videos comerciales.
   - **Regla de búsqueda:** Para rastrear una patente nunca debe usarse la marca o denominación comercial de la máquina (ej. *"Galleta 2000"*), sino la descripción funcional o sintáctica objetiva de la invención (ej. *"dispositivo mecánico de extrusión y corte de masa viscosa"*).

3. **Biomimética y análisis de sistemas naturales (Biónica):**
   - La naturaleza optimiza la transferencia de energía y masa bajo esfuerzos estructurales mínimos. Si una máquina opera bajo geometrías que inducirían daño estructural en un ser biológico, la máquina demandará mayor masa, materiales exóticos de alta resistencia y disipadores de esfuerzo, encareciendo el costo de manufactura.



![Transferencia de principios biológicos a la ingeniería: aerodinámica del halcón peregrino aplicada a aeronaves furtivas, aletas con tubérculos de ballena jorobada para palas eólicas de alto torque, frutos de bardana para el velcro y pico del martín pescador para mitigar la onda de choque en trenes de alta velocidad.](imagenes/CONTROL 1_video_CAP_04_2125s.jpg)



| Fenómeno / Organismo Biológico | Adaptación Funcional Natural | Transferencia Mecatrónica / Tecnológica | Beneficio Ingenieril Cuantitativo |
| :--- | :--- | :--- | :--- |
| **Halcón peregrino** ($v \approx 300\,\text{km/h}$) | Apéndices y deflectores nasales cónicos; perfil aerodinámico de baja resistencia. | Conos de entrada en turborreactores y perfiles de fuselaje subsónico/supersónico. | Regulación de la presión dinámica de aire; mitigación del riesgo de colapso por onda de choque. |
| **Ballena jorobada** (*Megaptera novaeangliae*) | Protuberancias (tubérculos) en el borde de ataque de las aletas pectorales. | Álabes de turbinas eólicas e impulsores hidráulicos con bordes sinuosos. | Retardo del desprendimiento de capa límite; incremento de sustentación y torque a bajos regímenes de viento. |
| **Pico de martín pescador** (*Alcedo atthis*) | Geometría cónica de transición suave entre medios con gradiente de densidad (aire-agua). | Perfil aerodinámico de la proa del tren bala Shinkansen Serie 500. | Disipación gradual del gradiente de presión atmosférica al entrar en túneles; eliminación del estampido sónico (*tunnel boom*). |

4. **Analogía con sistemas existentes:**
   - Ante el diseño de una máquina para procesar una materia prima sin antecedentes directos en la industria nacional, es imperativo extrapolar soluciones desde productos de morfología, textura, tamaño o reología equivalente (ej. cosechadoras de papas a partir de cosechadoras de maní; dosificado de salsas espesas a partir de maquinaria de sachets de salsa de tomate o mostaza).



![Principio de analogía funcional: cosechadora de papas comparada directamente frente a cosechadora de maní, compartiendo cuchillas de penetración, rejas de cribado vibratorio y fajas de elevación.](imagenes/CONTROL 1_video_CAP_05_2725s.jpg)



---

### 2.3. Métodos Intuitivos y Creativos Grupales

> **Intuición en palabras simples:**
> La intuición es una respuesta cognitiva no lineal e involuntaria: no puedes obligar al cerebro a tener una idea brillante al instante, pero sí puedes crear el entorno fértil para que ocurra. Los métodos intuitivos formales rompen el sesgo técnico tradicional de los ingenieros, combinando perspectivas de disciplinas ajenas o desacoplando la emisión de ideas de la crítica destructiva inmediata.

1. **Lluvia de Ideas (*Brainstorming*):**
   - Panel de 5 a 15 integrantes con moderador designado.
   - **Regla de oro:** Prohibición absoluta de criticar o juzgar las ideas en la fase de generación. El juicio prematuro inhibe conceptos divergentes que luego pueden refinarse.
   - **Estructura horizontal:** Evitar la presencia dominante de figuras de autoridad jerárquica directa (jefaturas) para suprimir la autocensura. Integrar perfiles multidisciplinarios (psicología, diseño, manufactura) que formulen cuestionamientos ajenos al sesgo operativo de la ingeniería mecánica.

2. **Método 6-3-5 (*Brainwriting*):**
   - 6 participantes escriben 3 ideas técnicas de solución en una matriz de papel en 5 minutos.
   - La hoja rota secuencialmente hacia el participante lateral, quien debe integrar, madurar o expandir las 3 ideas previas durante 5 rondas más.
   - Produce un total de:

$$N_{\text{ideas}} = 6\,\text{participantes} \times 3\,\text{ideas/fila} = 18\,\text{conceptos primarios}$$

Madurados consecutivamente a través de $6 \times 5 = 30$ intervenciones acumuladas sin interferencias verbales.

3. **Método de la Galería:**
   - Fase individual de bosquejo técnico rápido (15 minutos).
   - Publicación simultánea de los dibujos conceptuales sobre un panel común.
   - Contemplación silenciosa grupal para detectar analogías cruzadas, seguida de una segunda iteración de síntesis y perfeccionamiento en mesa de diseño.

4. **Método Delphi:**
   - Consulta iterativa e independiente a un panel de expertos ciegos (sin contacto directo mutuo para evitar el sesgo de conformidad social).
   - En el estándar PMBOK del *Project Management Institute* (PMI), se aplica prioritariamente para estimación de plazos, contingencias y costos mediante juicio de expertos; en diseño mecánico se aplica para validar factibilidad de conceptos no convencionales.

5. **Sinéctica (Gordon):**
   - Basada en el principio de *"hacer de lo extraño algo familiar y de lo familiar algo extraño"*.
   - **Condición operativa estricta:** Está vedado plantear la solución en terminología técnica de ingeniería (ej. no se debe decir *"mecanismo articulado con traslación axial neumática para remoción de sedimentos"*). Se debe forzar una analogía con dominios no técnicos o semitécnicos de la vida cotidiana (ej. *"actuar como el mecanismo elástico desplegable de un paraguas"*).
   - **Caso de estudio:** Para la extracción no quirúrgica de cálculos renales ramificados, la analogía sincrética del paraguas derivó en los extractores endoscópicos con canastilla de alambre con memoria de forma (nitinol), que entran retraídos y se abren radialmente para atrapar y arrastrar la litiasis.

---

### 2.4. Métodos Discursivos y Esquemas de Clasificación Multifunción

A diferencia de los métodos intuitivos, los métodos discursivos siguen una lógica determinística y deductiva:

#### 2.4.1. Estudio Sistemático de Procesos y Leyes Físicas
Consiste en inspeccionar las ecuaciones analíticas gobernantes del fenómeno y diseñar sensores o actuadores intermedios que midan o manipulen las variables elementales del modelo matemático en lugar de buscar una medición directa.

**Ejemplo 1: Medición de viscosidad dinámica $\mu$:**
A partir de la Ley de Newton de la viscosidad:

$$\tau = \mu \frac{du}{dy} \Longrightarrow \mu = \frac{\tau}{\dfrac{du}{dy}}$$

donde:
- $\tau$ es el esfuerzo cortante inducido en el fluido $[\text{N/m}^2 = \text{Pa}]$.
- $\mu$ es la viscosidad dinámica del fluido $[\text{Pa}\cdot\text{s}]$.
- $\dfrac{du}{dy}$ es el gradiente transversal de velocidad $[\text{s}^{-1}]$.

**`Lectura:`** Para instrumentar un viscosímetro automático continuo no se mide el "espesor" del fluido de forma empírica; se impone un gradiente de velocidad conocido mediante un cilindro rotatorio con separación geométrica fija $dy$ y se mide el torque resistente en el eje (que determina directamente $\tau$).

**Ejemplo 2: Medición de aceleración $a$:**
A partir de la Segunda Ley de Newton para un cuerpo en movimiento rectilíneo:

$$\sum F = m a \Longrightarrow a = \frac{\sum F}{m}$$

donde:
- $\sum F$ es la fuerza neta inercial transmitida a la masa de prueba $[\text{N}]$.
- $m$ es la masa sísmica calibrada del dispositivo $[\text{kg}]$.
- $a$ es la aceleración del sistema $[\text{m/s}^2]$.

**`Lectura:`** En vez de instrumentar sensores ópticos para registrar dos velocidades y computar derivadas temporales $\frac{\Delta v}{\Delta t}$ (muy sensibles al ruido de alta frecuencia), el acelerómetro confina una masa de prueba $m$ conocida y sensa la fuerza inercial mediante la deformación de un cristal piezoeléctrico o puente piezorresistivo ($\Delta V \propto F$).

#### 2.4.2. Matriz de Clasificación de Movimientos y Funciones Acopladas (Multifunción)

> **Intuición en palabras simples:**
> Si un cliente te pide una máquina que estampe una costura en forma de zigzag o de onda cuadrada, el instinto común del ingeniero contemporáneo es sobrediseñar: montar un brazo robótico de 6 ejes o un sistema CNC cartesiano servoaccionado. No obstante, si combinas un movimiento armónico simple en la aguja y una rotación continua en la mesa, la trayectoria relativa resultante genera exactamente la curva sin necesidad de sensores ópticos, microcontroladores ni lazos de control cerrados.



![Esquema de clasificación bidimensional de movimientos para generar patrones en alfombras/telas. La combinación de rotación de tela con rotación más oscilación del aplicador produce directamente contornos ortogonales cerrados.](imagenes/CONTROL 1_video_CAP_07_4950s.jpg)



Cuando un grupo propone como concepto de solución una entidad cinemática compleja multifunción (por ejemplo, un manipulador robótico industrial o un vehículo aéreo no tripulado para mover cajas junto a una línea de producción), el docente impone la **obligatoriedad de construir una matriz de clasificación de combinaciones elementales**:

1. Se descomponen los grados de libertad en ejes cinemáticos desacoplados para la pieza ($S_1, S_2, \dots$) y para la herramienta/aplicador ($A_1, A_2, \dots$): estacionario, traslación, oscilación lineal, rotación pura, y sus composiciones básicas.
2. Se evalúa el espacio solución generado por la superposición de trayectorias.
3. Si una combinación de mecanismos de velocidad angular constante genera la envolvente geométrica requerida, **la solución mecatrónica basada en control digital y servomotores queda descartada** por sobrecosto y menor confiabilidad operativa.

---

### 2.5. Confiabilidad de Sistemas y Reducción del Número de Componentes

Un axioma fundamental del diseño mecatrónico y mecánico es: **a menor número de piezas y menor diversidad de tipologías, mayor es la confiabilidad intrínseca de la máquina y menor es su costo de ciclo de vida**.

Sea una máquina compuesta por $k$ subsistemas o componentes independientes configurados funcionalmente en serie (la falla de un solo componente induce la parada total del sistema). La confiabilidad global del sistema $R_s$ bajo la hipótesis de fallas estadísticas no correlacionadas se calcula según la regla del producto de fiabilidades:

$$R_s = \prod_{i=1}^{k} R_i = R_1 \cdot R_2 \cdots R_k$$

donde:
- $R_s$ es la probabilidad de que el sistema completo opere sin fallas durante un tiempo de misión $T$ prefijado $[0 \le R_s \le 1]$.
- $R_i$ es la confiabilidad individual del componente $i$-ésimo para el mismo periodo $[0 \le R_i \le 1]$.
- $k$ es el número total de componentes críticos en la cadena serie funcional [adimensional].

Si se asume que todos los componentes se seleccionan con un estándar de confiabilidad industrial idéntico $R_i = R_{\text{nom}}$, la ecuación se reduce a:

$$R_s = (R_{\text{nom}})^k$$

**`Lectura:`** La confiabilidad de una cadena funcional en serie decae exponencialmente conforme se incrementa el número de componentes físicos o lazos electrónicos involucrados.

<figure class="diagram">
<svg viewBox="0 0 720 180" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#163a6b"/>
    </marker>
  </defs>
  
  <!-- Flow input -->
  <line x1="20" y1="90" x2="65" y2="90" stroke="#163a6b" stroke-width="2" marker-end="url(#arr)"/>
  <text x="42" y="80" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="12" fill="#0f294a">Entrada</text>

  <!-- Component 1 -->
  <rect x="70" y="60" width="105" height="60" rx="5" fill="#eef4fc" stroke="#163a6b" stroke-width="2"/>
  <text x="122" y="88" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="12" font-weight="bold" fill="#0f294a">Parte 1</text>
  <text x="122" y="106" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="11" fill="#444">R_1 = 0.90</text>

  <line x1="175" y1="90" x2="215" y2="90" stroke="#163a6b" stroke-width="2" marker-end="url(#arr)"/>

  <!-- Component 2 -->
  <rect x="220" y="60" width="105" height="60" rx="5" fill="#eef4fc" stroke="#163a6b" stroke-width="2"/>
  <text x="272" y="88" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="12" font-weight="bold" fill="#0f294a">Parte 2</text>
  <text x="272" y="106" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="11" fill="#444">R_2 = 0.90</text>

  <line x1="325" y1="90" x2="365" y2="90" stroke="#163a6b" stroke-width="2" marker-end="url(#arr)"/>

  <!-- Ellipsis -->
  <circle cx="385" cy="90" r="3" fill="#163a6b"/>
  <circle cx="400" cy="90" r="3" fill="#163a6b"/>
  <circle cx="415" cy="90" r="3" fill="#163a6b"/>

  <line x1="435" y1="90" x2="475" y2="90" stroke="#163a6b" stroke-width="2" marker-end="url(#arr)"/>

  <!-- Component k -->
  <rect x="480" y="60" width="105" height="60" rx="5" fill="#eef4fc" stroke="#163a6b" stroke-width="2"/>
  <text x="532" y="88" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="12" font-weight="bold" fill="#0f294a">Parte 10</text>
  <text x="532" y="106" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="11" fill="#444">R_10 = 0.90</text>

  <line x1="585" y1="90" x2="635" y2="90" stroke="#163a6b" stroke-width="2" marker-end="url(#arr)"/>
  <text x="665" y="85" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="12" font-weight="bold" fill="#b01b1b">R_s = 34.86%</text>
  <text x="665" y="102" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="11" fill="#666">(Falla masiva)</text>
</svg>
<figcaption>Cadena de confiabilidad serie para un sistema mecatrónico: la tasa de supervivencia global cae drásticamente ante el aumento indiscriminado de componentes elementales.</figcaption>
</figure>

---

### 2.6. Metodologías de Evaluación de Conceptos de Solución

Una vez sintetizados cuatro conceptos de solución globales a partir de la matriz morfológica, estos se someten a un proceso en dos etapas: **filtrado de viabilidad** y **evaluación formal multicriterio**.

```
[4 Conceptos de Solución]
          │
          ▼
┌───────────────────────────────────────────────┐
│     FILTRO DE VIABILIDAD (Checklist)          │
│ • ¿Compatible técnicamente?                   │
│ • ¿Cumple requerimientos obligatorios?        │
│ • ¿Realizable en taller y laboratorio?         │
│ • ¿Dentro de costos preliminares?             │
│ • ¿Seguridad y ergonomía garantizada?         │
│ • ¿Conocimiento técnico dominado por equipo?  │
└───────────────────────────────────────────────┘
          │ (Todos deben ser Sí / +)
          ▼
┌───────────────────────────────────────────────┐
│     EVALUACIÓN FORMAL MULTICRITERIO           │
├───────────────────────┬───────────────────────┤
│ MÉTODO VDI 2225       │ MÉTODO COSTO-BENEFICIO│
│ • Lista horizontal    │ • Árbol jerárquico    │
│ • Pesos uniformes     │ • Ponderación hojas   │
│ • Escala 0 a 4        │ • Escala 0 a 10       │
│ • Desacopla Tec/Econ  │ • Suma ponderada pura │
└───────────────────────┴───────────────────────┘
          │
          ▼
[Selección de Variante Ganadora (Análisis de Riesgo y Perfil Balanceado)]
```

#### 2.6.1. Filtro de Decisión Preliminar (Matriz de Pase/No-Pase)
Verifica que cada concepto satisfaga simultáneamente las condiciones de contorno obligatorias mediante una matriz binaria ($+/-$):
- **Compatibilidad física:** Las interfaces cinemáticas, eléctricas e hidráulicas entre módulos deben acoplarse armónicamente.
- **Cumplimiento estricto de requerimientos:** Satisface todas las demandas fijas ($D$).
- **Factibilidad de manufactura:** Realizable con la capacidad de planta o talleres disponibles.
- **Presupuesto límite:** Costo directo preliminar inferior a la cota máxima fijada.
- **Seguridad humana y ambiental:** No genera emanaciones tóxicas ni riesgos mecánicos incontrolables.
- **Conocimiento técnico disponible:** El equipo debe poseer los fundamentos de cálculo para modelar, simular y gobernar la solución.

#### 2.6.2. Método VDI 2225 (Norma Alemana)
- **Estructura:** Lista plana u horizontal de criterios técnicos y económicos (sin árbol jerárquico).
- **Ponderación:** No se pondera ($w_i = 1/n$). Asume que en etapas conceptuales preliminares cualquier ponderación subjetiva induce un sesgo de falsa precisión analítica.
- **Escala de calificación:** Escala discreta de 5 niveles ($0$ a $4$):
  - $0$: Insatisfactorio / Inadmisible.
  - $1$: Apenas aceptable.
  - $2$: Aceptable / Suficiente.
  - $3$: Bueno.
  - $4$: Muy bueno (ideal / óptimo del estado del arte).
- **Tratamiento económico:** Se calcula independientemente una calificación de valor técnico ($X$) y una de valor económico ($Y$), mapeándose en un diagrama de dispersión bidimensional $X$-$Y$ para buscar la variante que más se acerque a $(1.0, 1.0)$.

#### 2.6.3. Método de Costo-Beneficio / Suma Ponderada (Pahl & Beitz)
- **Estructura:** Árbol jerárquico de objetivos ramificado en niveles sucesivos (Meta Global $\rightarrow$ Objetivos Generales $\rightarrow$ Criterios de Evaluación $\rightarrow$ Subcriterios/Hojas).
- **Ponderación estricta:** En cada nodo del árbol, los subobjetivos hijos se reparten una suma de pesos igual a $1.0$ ($100\%$). El peso final de cada hoja evaluable $w_j$ se calcula multiplicando todas las fracciones relativas a lo largo de su rama descendente:

$$w_j = \prod_{k \in \text{rama}(j)} w_{k,\text{rel}} \quad \text{con} \quad \sum_{j=1}^{p} w_j = 1.0$$

donde:
- $w_j$ es el peso absoluto normalizado de la hoja $j$-ésima del árbol de criterios [adimensional].
- $w_{k,\text{rel}}$ es la ponderación local del nodo $k$-ésimo en su nivel jerárquico correspondiente [adimensional].
- $p$ es el número total de hojas terminales del árbol evaluadas efectivamente [adimensional].

**`Lectura:`** La ponderación absoluta de cada criterio terminal refleja con exactitud matemática su peso relativo respecto al éxito global de la máquina.

- **Escala de puntuación:** Rango continuo o discreto de $0$ a $10$ puntos.
- **Puntuación ponderada global de la variante $V$:**

$$\Phi_V = \sum_{j=1}^{p} w_j \cdot g_{j,V}$$

donde:
- $\Phi_V$ es el índice de mérito global de la variante o concepto de solución evaluado $[0 \le \Phi_V \le 10]$.
- $w_j$ es el peso global del criterio de la hoja terminal $j$ [adimensional].
- $g_{j,V}$ es la calificación asignada a la variante $V$ en el criterio $j$ $[0 \le g_{j,V} \le 10]$.

---

## 3. Fórmulas, Metodologías y Tablas de Criterios

### 3.1. Resumen de Modelos Matemáticos y Ecuaciones del Diseño Conceptual

| Ecuación y Modelo | Variables y Unidades | Condición de Validez e Hipótesis |
| :--- | :--- | :--- |
| **Espacio de Soluciones Morfológico:**<br>$$N_t = \prod_{i=1}^{m} n_i$$ | $N_t$: alternativas globales [-]<br>$m$: funciones [-]<br>$n_i$: soluciones/función [-] | Subfunciones mutuamente excluyentes e independientes entre sí. |
| **Confiabilidad en Cadena Serie:**<br>$$R_s = \prod_{i=1}^{k} R_i = (R_{\text{nom}})^k$$ | $R_s$: confiabilidad total [-]<br>$R_i$: confiabilidad de pieza $i$ [-]<br>$k$: número de componentes [-] | Componentes independientes en serie sin redundancia funcional; falla de uno detiene la máquina. |
| **Peso Absoluto en Árbol de Objetivos:**<br>$$w_j = \prod_{k \in \text{rama}} w_{k,\text{rel}}$$ | $w_j$: peso de hoja terminal [-]<br>$w_{k,\text{rel}}$: peso local de nodo [-] | La suma de pesos locales en cada bifurcación del árbol debe sumar estrictamente $1.00$ ($100\%$). |
| **Valor Ponderado Global (Costo-Beneficio):**<br>$$\Phi_V = \sum_{j=1}^{p} w_j \cdot g_{j,V}$$ | $\Phi_V$: mérito global de variante $[0, 10]$<br>$w_j$: peso global de criterio [-]<br>$g_{j,V}$: nota de variante en criterio $j$ $[0, 10]$ | Se evalúa la arquitectura de la máquina completa, **nunca componentes o funciones aisladas**. |

---

### 3.2. Comparación Metodológica de Selección Multicriterio

| Atributo / Parámetro | Método VDI 2225 (Norma Alemana) | Método Costo-Beneficio (Suma Ponderada) | Matriz de Pugh |
| :--- | :--- | :--- | :--- |
| **Estructura de Criterios** | Horizontal / Plana (sin subniveles). | Árbol jerárquico ramificado en hojas. | Tabla plana con concepto de referencia (*datum*). |
| **Ponderación ($w_j$)** | Idéntica para todos los criterios ($w_i = 1$). | Asignación fraccional estricta ($\sum w_j = 1$). | Generalmente cualitativa ($+$, $-$, $0$). |
| **Escala de Puntuación** | $0$ a $4$ (enteros discretos). | $0$ a $10$ (escalas analíticas interpoladas). | Relativa: mejor ($+$), igual ($S$), peor ($-$). |
| **Grado de Objetividad** | Moderado (exige experiencia del proyectista). | Elevado (fuerza la justificación técnica de pesos). | Bajo a moderado (depende del *datum* elegido). |
| **Valoración Económica** | Separada en eje $Y$ cartesiano. | Integrada como subcriterio en la suma ponderada. | Trata el costo como un criterio cualitativo más. |

---

## 4. Ejemplos Resueltos Paso a Paso, Implementación y Código de Clase

### 4.1. Ejemplo 1: Cálculo de la Confiabilidad Sistémica por Acumulación de Componentes

#### Contexto y Objetivo
Un proyectista mecatrónico debe decidir entre dos conceptos para accionar el alimentador de una línea de embolsado continuo:
- **Concepto A (Mecanismo articulado directo):** Consta de 3 componentes principales en la cadena de transmisión de potencia.
- **Concepto B (Sistema cinemático compuesto con actuadores auxiliares):** Consta de 10 componentes en serie (engranajes, levas intermedias, acoples flexibles, rodamientos intermedios y sensores de límite).

Se requiere calcular la confiabilidad global del sistema para ambos conceptos asumiendo componentes mecánicos y electrónicos con confiabilidad individual unitaria $R_i = 0.90$ ($90\%$) para un horizonte de operación anual.

#### Datos y Parámetros
- Confiabilidad individual nominal: $R_{\text{nom}} = 0.90$.
- Componentes en serie Concepto A: $k_A = 3$.
- Componentes en serie Concepto B: $k_B = 10$.

#### Estrategia
Aplicar la ley de multiplicación de confiabilidades independientes en configuraciones funcionales en serie puras.

#### Resolución Paso a Paso

**Paso 1: Cálculo de la confiabilidad del Concepto A ($k = 3$ componentes)**

Sustituyendo $k_A = 3$ en la ecuación exponencial:

$$R_{s,A} = (R_{\text{nom}})^3 = (0.90)^3 = 0.7290$$

$$\Longrightarrow R_{s,A} = 72.90\%$$

**Paso 2: Cálculo de la confiabilidad del Concepto B ($k = 10$ componentes)**

Sustituyendo $k_B = 10$ en la misma formulación:

$$R_{s,B} = (R_{\text{nom}})^{10} = (0.90)^{10}$$

Calculando la potencia numérica:

$$R_{s,B} = 0.348678 \dots \approx 34.87\%$$

**Paso 3: Verificación e interpretación técnica**
- Para el **Concepto A**, de cada 100 máquinas operando en planta durante el año, aproximadamente $73$ completarán su misión sin paradas imprevistas.
- Para el **Concepto B**, únicamente $35$ de cada 100 máquinas sobrevivirán el año sin requerir intervención de mantenimiento correctivo.
- **Conclusión de ingeniería:** El exceso injustificado de componentes reduce la disponibilidad operativa en más del doble ($72.90\%$ frente a $34.87\%$). Por ende, la simplicidad cinemática prima sobre el sobrediseño mecatrónico.

---

### 4.2. Ejemplo 2: Evaluación Multicriterio por el Método de Costo-Beneficio (Pahl & Beitz)

#### Contexto y Objetivo
Se evalúan dos variantes de motorización y chasis para un sistema electromecánico móvil. Se cuenta con un árbol de tres criterios terminales:
1. **Bajo consumo energético específico ($C_1$).**
2. **Baja relación de masa por unidad de potencia ($C_2$).**
3. **Simplicidad de componentes y accesibilidad de mantenimiento ($C_3$).**

Se debe determinar el peso global de cada hoja del árbol, tabular los parámetros físicos medidos/estimados, transformarlos a la escala unificada de $0$ a $10$, calcular el índice de mérito ponderado $\Phi_V$ para la Variante 1 y resolver el criterio de selección en caso de empate frente a la Variante 2.

#### Datos y Ponderación del Árbol
- **Nivel 1:**
  - Eficiencia físico-operativa: $w_{\text{N1,1}} = 0.60$ ($60\%$).
  - Mantenibilidad y manufactura: $w_{\text{N1,2}} = 0.40$ ($40\%$).
- **Nivel 2 (Bifurcaciones locales):**
  - La Eficiencia físico-operativa se divide en:
    - Consumo energético ($C_1$): $w_{C1,\text{rel}} = 0.50$ (es decir, el $50\%$ de $0.60$).
    - Relación masa/potencia ($C_2$): $w_{C2,\text{rel}} = 0.50$ (es decir, el $50\%$ de $0.60$).
  - Mantenibilidad y manufactura se asigna directamente a:
    - Simplicidad y accesibilidad ($C_3$): $w_{C3,\text{rel}} = 1.00$ ($100\%$ de $0.40$).

#### Escala de Calificación Funcional

| Puntos ($g_j$) | Consumo Específico ($C_1$) | Relación Masa/Potencia ($C_2$) | Simplicidad y Mantenimiento ($C_3$) |
| :---: | :---: | :---: | :---: |
| **$10$** | $< 200\,\text{g/kWh}$ | $< 1.5\,\text{kg/kW}$ | Mecanismo directo sin herramientas especiales |
| **$9$** | $200 - 230\,\text{g/kWh}$ | $1.5 - 1.8\,\text{kg/kW}$ | Desmontaje rápido modular (1 herramienta) |
| **$8$** | $230 - 250\,\text{g/kWh}$ | $1.8 - 2.1\,\text{kg/kW}$ | Mantenimiento estándar en taller |
| **$7$** | $250 - 280\,\text{g/kWh}$ | $2.1 - 2.5\,\text{kg/kW}$ | Desmontaje requiere utillaje específico |
| $\le \mathbf{6}$ | $> 280\,\text{g/kWh}$ | $> 2.5\,\text{kg/kW}$ | Desensamblaje complejo; riesgo de rotura |

#### Parámetros Técnicos Obtenidos para la Variante 1
- Consumo específico: $240\,\text{g/kWh}$.
- Relación masa/potencia: $1.7\,\text{kg/kW}$.
- Mantenimiento: desmontaje estándar de taller de mediana accesibilidad.

#### Resolución Paso a Paso

**Paso 1: Cálculo de los pesos globales absolutos ($w_j$)**

Multiplicando los pesos relativos a lo largo de cada rama:

$$w_1 = w_{\text{N1,1}} \cdot w_{C1,\text{rel}} = 0.60 \cdot 0.50 = 0.30 \quad (30\%)$$

$$w_2 = w_{\text{N1,1}} \cdot w_{C2,\text{rel}} = 0.60 \cdot 0.50 = 0.30 \quad (30\%)$$

$$w_3 = w_{\text{N1,2}} \cdot w_{C3,\text{rel}} = 0.40 \cdot 1.00 = 0.40 \quad (40\%)$$

**Verificación de la suma de pesos:**

$$\sum_{j=1}^{3} w_j = 0.30 + 0.30 + 0.40 = 1.00 \quad [100\%]$$

**Paso 2: Asignación de puntuaciones funcionales ($g_{j,\text{V1}}$) para la Variante 1**
- Para $C_1$: El valor medido es $240\,\text{g/kWh}$. Al ubicarse en el intervalo $[230, 250]\,\text{g/kWh}$, corresponde una nota de $g_{1,\text{V1}} = 8$.
- Para $C_2$: El valor medido es $1.7\,\text{kg/kW}$. Al ubicarse en el intervalo $[1.5, 1.8]\,\text{kg/kW}$, corresponde una nota de $g_{2,\text{V1}} = 9$.
- Para $C_3$: El mantenimiento estándar en taller califica con una nota de $g_{3,\text{V1}} = 8$.

**Paso 3: Cálculo del mérito ponderado $\Phi_{\text{V1}}$**

Multiplicando cada calificación por su peso global correspondiente:

$$\Phi_{\text{V1}} = w_1 \cdot g_{1,\text{V1}} + w_2 \cdot g_{2,\text{V1}} + w_3 \cdot g_{3,\text{V1}}$$

$$\Phi_{\text{V1}} = (0.30)(8) + (0.30)(9) + (0.40)(8)$$

$$\Phi_{\text{V1}} = 2.40 + 2.70 + 3.20 = 8.30$$

$$\Longrightarrow \Phi_{\text{V1}} = 8.30 \quad (\text{sobre } 10.00)$$

**Paso 4: Análisis de empate técnico frente a la Variante 2 y perfil de riesgo**
Supóngase que la Variante 2 obtuvo idéntica puntuación global final:

$$\Phi_{\text{V2}} = 8.30$$

Al desglosar las calificaciones individuales por criterio se observa:
- **Variante 1:** $g_{1,\text{V1}} = 8$, $g_{2,\text{V1}} = 9$, $g_{3,\text{V1}} = 8$ (perfil balanceado).
- **Variante 2:** $g_{1,\text{V2}} = 10$, $g_{2,\text{V2}} = 10$, $g_{3,\text{V2}} = 5.75$ (perfil extremo).

$$\Phi_{\text{V2}} = (0.30)(10) + (0.30)(10) + (0.40)(5.75) = 3.00 + 3.00 + 2.30 = 8.30$$



![Diagrama de evaluación de perfiles de variantes: la Variante 1 presenta un perfil uniforme y robusto frente a la Variante 2, que exhibe una deficiencia severa en uno de los criterios.](imagenes/CONTROL 1_video_CAP_08_9500s.jpg)



> **Criterio de desempate en examen y diseño:**
> Aunque matemáticamente $\Phi_{\text{V1}} = \Phi_{\text{V2}} = 8.30$, **se selecciona indefectiblemente la Variante 1**. La Variante 2 presenta una puntuación de $5.75$ en mantenibilidad (punto débil crítico). Un concepto con puntuaciones polarizadas introduce un riesgo inadmisible de falla catastrófica en el ciclo de vida del producto. La mejor variante es siempre aquella que posee el perfil más balanceado y homogéneo.

---

### 4.3. Implementación Computacional: Algoritmo de Evaluación Multicriterio en Python

El siguiente script implementa la evaluación de conceptos, el cálculo del índice ponderado, la verificación de integridad de pesos y el análisis de varianza para desempates por perfil de riesgo:

```python
import numpy as np

def evaluar_conceptos(criterios, pesos, variantes):
    """
    Evalúa conceptos de solución mediante suma ponderada y análisis de riesgo.
    
    Parámetros:
    - criterios: lista de strings con nombres de criterios.
    - pesos: lista o arreglo 1D con pesos absolutos normalizados (suman 1.0).
    - variantes: diccionario {nombre_variante: lista_calificaciones_0_a_10}.
    """
    pesos = np.array(pesos, dtype=float)
    
    # Verificación de consistencia del árbol de objetivos
    assert np.isclose(np.sum(pesos), 1.0, atol=1e-4), "Error: Los pesos deben sumar 1.0"
    
    resultados = {}
    print("=" * 68)
    print(f"{'CRITERIO':<25} | {'PESO':<6} | " + " | ".join([f"{v:<12}" for v in variantes.keys()]))
    print("=" * 68)
    
    for i, crit in enumerate(criterios):
        fila_notas = " | ".join([f"{variantes[v][i]:<12.2f}" for v in variantes.keys()])
        print(f"{crit:<25} | {pesos[i]:<6.2f} | {fila_notas}")
    
    print("-" * 68)
    
    for nom, notas in variantes.items():
        notas = np.array(notas, dtype=float)
        assert len(notas) == len(pesos), f"Error de dimensión en variante {nom}"
        
        # Cálculo de suma ponderada
        score_global = np.sum(pesos * notas)
        # Cálculo de varianza como indicador de riesgo (perfil desbalanceado)
        varianza = np.var(notas)
        
        resultados[nom] = {
            "score": score_global,
            "varianza": varianza,
            "min_nota": np.min(notas)
        }
        print(f"PUNTUACIÓN GLOBAL {nom:<10}: {score_global:.4f} (Varianza: {varianza:.4f}, Mín: {np.min(notas):.2f})")
    
    print("=" * 68)
    
    # Criterio de selección: mayor score; en empate, menor varianza (perfil balanceado)
    ganador = sorted(resultados.keys(), 
                     key=lambda k: (np.round(resultados[k]["score"], 4), -resultados[k]["varianza"]), 
                     reverse=True)[0]
    
    print(f"\n>> CONCEPTO SELECCIONADO: {ganador} <<")
    if len(variantes) >= 2:
        keys = list(variantes.keys())
        if np.isclose(resultados[keys[0]]["score"], resultados[keys[1]]["score"], atol=1e-3):
            print("Justificación: Ante empate en puntaje ponderado, se elige el concepto con menor")
            print("varianza de notas (perfil más homogéneo y sin puntos débiles críticos).")
            
    return ganador

# Datos del caso de estudio visto en clase
criterios = [
    "Consumo Específico", 
    "Relación Masa/Potencia", 
    "Simplicidad y Mant."
]
pesos = [0.30, 0.30, 0.40]

variantes = {
    "Variante 1": [8.0, 9.0, 8.0],
    "Variante 2": [10.0, 10.0, 5.75]
}

concepto_optimo = evaluar_conceptos(criterios, pesos, variantes)
```

#### Cómo funciona este código paso a paso:
1. **Validación del vector de ponderación:** Comprueba rigurosamente mediante `np.isclose()` que la sumatoria de pesos absolutos del árbol sea exactamente igual a $1.0$.
2. **Cálculo del producto punto:** Ejecuta la formulación analítica $\Phi_V = \mathbf{w}^T \mathbf{g}_V$ para cada vector columna de notas de las variantes.
3. **Métrica de dispersión intrínseca:** Computa la varianza muestral $\sigma^2 = \frac{1}{p}\sum (g_j - \bar{g})^2$. Una varianza elevada delata la presencia de criterios desatendidos o notas al límite del rechazo.
4. **Algoritmo de desempate determinístico:** Ordena los conceptos con clave primaria en el puntaje global ponderado y clave secundaria en la inversa de la varianza, asegurando que ante puntuaciones idénticas prevalezca la arquitectura técnica más robusta y balanceada.

---

### 4.4. Análisis Crítico de Diagramas Funcionales (Revisión de Casos de Pahl & Beitz)

Durante la sesión se analizaron los diagramas de funciones clásicos de la literatura para una máquina de ensayo de tracción universal y una cosechadora de papas:



![Diagrama de bloques simplificado para máquina de ensayo de tracción según Pahl & Beitz.](imagenes/CONTROL 1_video_CAP_09_9675s.jpg)





![Diagrama de funciones estructurado y descompuesto para cosechadora de papas.](imagenes/CONTROL 1_video_CAP_10_9700s.jpg)



#### Observación Docente y Corrección Metodológica:
- **Deficiencia en la literatura:** El docente señala que el diagrama de Pahl & Beitz para la máquina de tracción condensa en un único bloque la acción *"Cargar probeta"* (*Load specimen*). En un proyecto de ingeniería mecatrónica real, esto constituye un error de modelado, ya que involucra subfunciones acopladas independientes: sujeción mordazas superior e inferior, alineamiento axial, precarga estática y sensado de carrera.
- **Flujos de desecho:** En máquinas agrícolas (cosechadora de papas), las funciones no pueden limitarse a la línea directa de procesamiento útil (arrancar $\rightarrow$ separar $\rightarrow$ recolectar). Es imperativo modelar formalmente los flujos secundarios de residuo: suelo, rocas, follaje y papas dañadas. Si una materia entra a la caja negra, debe existir una subfunción física explícita de eyección o evacuación para evitar atascamientos mecánicos.

---

## 5. Puntos Críticos del Profesor, Errores Comunes y Tips de Examen/Laboratorio

1. **PROHIBICIÓN de cajas negras en la Matriz Morfológica:**
   - <span class="critico">Penalización severa:</span> Si en la celda de una solución técnica se coloca un rectángulo rotulado *"reductor"*, *"actuador"* o *"mecanismo"*, la entrega será descalificada en ese ítem. Se exige el croquis del principio de trabajo interno (sistema biela-manivela, piñón-cremallera, husillo de bolas recirculantes, leva cilíndrica, etc.).
2. **PROHIBICIÓN de evaluar la matriz de Costo-Beneficio por función aislada:**
   - Error recurrente: Algunos grupos intentan aplicar el método de costo-beneficio a cada una de las 10 funciones individuales (generando $40$ tablas innecesarias). **El método de evaluación multicriterio se aplica únicamente a los $4$ conceptos de solución globales ya ensamblados**.
3. **El comodín injustificado de los brazos robóticos y drones:**
   - Colocar un brazo robótico de 6 GDL o un dron para transferir un producto entre fajas transportadoras contiguas está vetado, salvo que se demuestre analíticamente mediante la matriz de clasificación multifunción que no existe ningún mecanismo pasivo, rampa o empujador neumático capaz de resolver la cinemática.
4. **Criterio de empate en evaluación:**
   - En exámenes y rúbricas de diseño, ante dos conceptos con idéntica nota ponderada, nunca debe argumentarse que la elección es indistinta. Se selecciona siempre el concepto con **menor dispersión (perfil más balanceado)** para mitigar el riesgo de componentes al límite del fallo.
5. **Diferencia entre Precio de Venta y Costo de Fabricación:**
   - Para el filtro de presupuesto de la Práctica Calificada 1, debe emplearse como referencia una estimación gruesa del **costo directo de fabricación** (materiales, componentes comerciales y maquinado básico, estimando un recargo del $10\%$ a $15\%$ por tornillería y cableado), y no el precio de venta final de mercado de la competencia (el cual absorbe márgenes comerciales, distribución, garantías y marketing).

---

## Anexo: Entregables, Rúbrica y Fechas

1. **Entregables para la Práctica Calificada 1 (PC1 - Semana 5):**
   - **Lista de Requerimientos:** Matriz clasificada en demandas ($D$) y deseos ($W$), con tolerancias numéricas y normativas pertinentes.
   - **Estructura de Funciones Detallada:** Diagrama modular de hardware con flujos de masa, energía y señales, detallando explícitamente los flujos de desecho o recirculación.
   - **Matriz Morfológica:** Con al menos 4 alternativas de solución representadas gráficamente en corte o detalle interior para cada subfunción elemental.
   - **Síntesis de Conceptos:** Formulación de 4 conceptos de solución completos.
   - **Filtro de Viabilidad preliminar:** Checklist binario ($+/-$) de compatibilidad, factibilidad y competencias del equipo.
   - **Evaluación Multicriterio Formal:** Aplicación del método de Costo-Beneficio (árbol ponderado en escala de $0$ a $10$) para justificar la variante seleccionada hacia el diseño de detalle. El uso de la norma VDI 2225 se califica con puntaje menor debido a su carácter no ponderado simplificado.