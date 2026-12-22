# CONTROL 1 - Metodología de Diseño Sistemático: Matriz Morfológica y Evaluación Multicriterio de Conceptos de Solución (VDI 2225 y Suma Ponderada)

- **Curso:** Ingeniería de Control 1 / Diseño de Sistemas Mecánicos (MC56)
- **Docente:** Mag. Ing. Sergio Gonzales Lecaros
- **Clase:** video
- **Tema central:** Metodologías sistemáticas e intuitivas para la generación de principios de solución, construcción de la matriz morfológica, síntesis cinemática multifunción y evaluación cuantitativa multicriterio (Norma VDI 2225 y método de suma ponderada objetivo-económica)
- **Duración de grabación:** 164.1 min (~164 min de clase efectiva)

---

## 1. Resumen Ejecutivo y Objetivos de la Sesión

La presente sesión aborda la transición entre la estructura funcional (descomposición en subfunciones de caja negra) y la síntesis de arquitecturas físicas viables en ingeniería mecatrónica y mecánica. El diseño en ingeniería constituye un problema de frontera abierta (*ill-defined problem*), donde la meta es evitar la fijación prematura en una única solución empírica y explorar de forma metódica el espacio combinatorio de diseño.

> **Vocabulario base:**
> - **Subfunción:** Bloque operativo elemental de un solo paso que procesa flujos de energía, materia o señales.
> - **Principio de solución:** Efecto físico y realización geométrica/material concreta que ejecuta una subfunción.
> - **Concepto de solución:** Combinación integral y coordinada de principios de solución que satisface todas las funciones de la máquina.
> - **Matriz morfológica (Zwicky):** Herramienta tabular que cruza subfunciones en filas contra principios de solución alternativos en columnas.

Los objetivos pedagógicos y entregables de la sesión comprenden:
1. Clasificar y aplicar métodos de búsqueda de soluciones: convencionales (literatura, catálogos de competidores, bases de patentes, biomimética y analogías), intuitivos (Brainstorming, Método 6-3-5, Método de la Galería, Método Delphi y Sinéctica) y discursivos (deducción desde leyes físicas).
2. Construir correctamente la matriz morfológica rechazando representaciones esquemáticas vacías o cajas negras, exigiendo bocetos con visualización cinemática interna.
3. Evaluar el espacio de soluciones multifunción mediante matrices cinemáticas bidimensionales para evitar la sobredimensión con controladores activos o servomecanismos costosos (e.g., brazos robóticos o ejes CNC) cuando mecanismos cinemáticos pasivos resuelven la tarea.
4. Aplicar los filtros de viabilidad de Pahl & Beitz y evaluar rigurosamente cuatro conceptos de solución mediante el **Método de Suma Ponderada (Costo-Beneficio)** con árbol jerárquico y la **Norma VDI 2225** (separación técnica y económica), resolviendo empates mediante el análisis del perfil de varianza de criterios.

---

## 2. Desarrollo Teórico, Arquitecturas y Fundamento Físico/Matemático

### 2.1. Métodos Convencionales de Búsqueda de Información

**En sencillo:** Antes de intentar inventar mecanismos desde cero, se debe auditar exhaustivamente lo que la industria ya resolvió, qué normas rigen el mercado y qué límites de espacio y costo manejan los competidores directos.



![Clasificación general de métodos de búsqueda de soluciones: libros técnicos, catálogos comerciales, normas, patentes y biomimética](imagenes/CONTROL 1_video_CAP_03_1700s.jpg)



1. **Literatura técnica consolidada vs. Publicaciones científicas:**
   - *Libros y manuales técnicos (e.g., Machinery's Handbook, Shigley, Pahl & Beitz):* Presentan tecnología madura y fórmulas validadas. No reflejan las últimas prestaciones comerciales ni especificaciones de frontera.
   - *Papers de investigación primaria:* Proponen prototipos de laboratorio en niveles bajos de madurez tecnológica (*Technology Readiness Level*, $\text{TRL} \le 4$). No son recomendables para máquinas de despliegue industrial inmediato.
   - *Review Papers / Surveys:* Compendios del estado del arte que comparan cientos de tecnologías; permiten identificar tendencias globales consolidadas.
2. **Catálogos de fabricantes y publicaciones comerciales:**
   Es la fuente prioritaria para definir requerimientos cuantitativos competitivos. En componentes de automatización industrial (sensores, actuadores, PLCs), los catálogos revelan factores determinantes que no se enseñan en textos teóricos, tales como la directiva ambiental RoHS (*Restriction of Hazardous Substances*), grado de protección IP, rangos térmicos industriales y protocolos de bus de campo.



![Exploración paramétrica en distribuidores industriales (Digi-Key): selección por encapsulado, cumplimiento RoHS y señales analógicas normalizadas](imagenes/CONTROL 1_video_CAP_02_1550s.jpg)



3. **Búsqueda en bases de datos de patentes (Google Patents, Espacenet, WIPO):**
   Las patentes contienen la descripción técnica detallada e inédita de mecanismos que los fabricantes protegen bajo carcasas cerradas.
   > **Cuidado en examen / laboratorio:** Nunca busque una patente por la marca comercial del producto (e.g., "Galleta 2000"). Las patentes se registran con títulos funcionales genéricos descriptivos (e.g., "Aparato y mecanismo de extrusión y corte rotativo de masa alimentaria").

### 2.2. Biomimética y Transferencia Analógica

**En sencillo:** La evolución natural optimiza geometrías y estructuras para minimizar el gasto energético y las tensiones mecánicas. La ingeniería transfiere estos principios físicos al diseño estructural y fluidodinámico.



![Ejemplos de biónica aplicada al diseño mecánico: halcón peregrino/bombardero, ballena jorobada/aerogenerador, fruto de bardana/velcro y martín pescador/tren bala](imagenes/CONTROL 1_video_CAP_04_2125s.jpg)



- **Caso Aerodinámico (Halcón peregrino $\rightarrow$ Fuselajes de alta velocidad):** El halcón peregrino alcanza más de $300\,\text{km/h}$ en picada. Para evitar que la presión dinámica destruya su sistema respiratorio, sus orificios nasales presentan tubérculos cónicos que desaceleran el flujo y dividen las ondas de choque. En ingeniería aeronáutica, estas formas se replican en toberas y geometrías de baja resistencia parásita.
- **Caso Hidrodinámico (Aleta de la ballena jorobada $\rightarrow$ Aspas eólicas):** Los tubérculos en el borde de ataque generan vórtices controlados que retrasan el desprendimiento de la capa límite, previniendo la entrada en pérdida (*stall*) a ángulos de ataque elevados y aumentando el torque a bajas velocidades de viento.
- **Caso Aeroacústico (Martín pescador $\rightarrow$ Tren bala Shinkansen):** El pico hidrodinámico del ave penetra el agua sin perturbación brusca de presión. Su adaptación al frontal del tren eliminó el estampido sónico (*tunnel boom*) al salir de túneles a alta velocidad.
- **Analogías entre dominios disímiles:** Si no existe una máquina comercial para una tarea específica (e.g., cosechar una variedad autóctona de tubérculo o embolsar salsas espesas artesanales), el diseñador debe mapear la función hacia procesos análogos existentes (e.g., cosechadoras de maní o dosificadoras de sachets de kétchup industrial).



![Transferencia analógica entre maquinaria agrícola: arquitectura cinemática compartida entre cosechadora de papas y cosechadora de maní](imagenes/CONTROL 1_video_CAP_05_2725s.jpg)



### 2.3. Métodos Intuitivos para la Generación de Conceptos

Cuando la descomposición funcional llega a un nivel atómico donde no existen soluciones de catálogo directas, se emplean métodos intuitivos estructurados en equipo:

| Método | Dinámica y Reglas de Operación | Ventaja Técnica Principal |
| :--- | :--- | :--- |
| **Brainstorming** | - $5$ a $15$ participantes de jerarquía técnica similar.<br>- Prohibición estricta de críticas o juicios en la fase de emisión.<br>- Enfoque multidisciplinario (e.g., mecánicos, electrónicos, diseñadores). | Evita la autocensura y maximiza el volumen de principios de solución heterogéneos. |
| **Método 6-3-5** | - $6$ participantes.<br>- Cada uno escribe $3$ ideas en una hoja ($5\,\text{min}$).<br>- Se rota la hoja $5$ veces hacia la derecha para que los demás expandan la idea. | Produce $108$ propuestas documentadas en $30\,\text{min}$, eliminando la dominancia verbal. |
| **Método de la Galería** | - Fase 1: Cada diseñador bosqueja soluciones individuales ($15\,\text{min}$).<br>- Fase 2: Exposición simultánea en pared/pizarra para contemplación colectiva.<br>- Fase 3: Rondas de mejora e integración de elementos observados. | Estimulación visual directa; acelera la síntesis de arquitecturas cinemáticas no triviales. |
| **Método Delphi** | - Consulta iterativa a panel de expertos externos mediante cuestionarios ciegos.<br>- Un moderador compila y retroalimenta las respuestas sin revelar autores. | Convergencia de juicio experto en estimación de costos y tiempos sin sesgos de estatus. |
| **Sinéctica (Gordon)** | - Uso obligatorio de analogías procedentes de **campos no técnicos ni médicos**.<br>- Prohibición de formular soluciones usando jerga técnica directa. | Rompe bloqueos mentales al mapear el problema a objetos cotidianos (e.g., mecanismo tipo paraguas). |

### 2.4. Métodos Discursivos: Estudio Sistemático de Procesos Físicos

**En sencillo:** En lugar de intentar medir o ejecutar una variable compleja de forma directa, se recurre a ecuaciones de la física elemental para descomponer la variable objetivo en magnitudes fácilmente medibles o generables.

**Ejemplo deductivo: Medición de Aceleración:**
1. *Definición cinemática directa:*

$$a(t) = \frac{dv(t)}{dt} = \frac{d^2 x(t)}{dt^2}$$

donde:
- $a(t)$: aceleración instantánea ($\text{m/s}^2$).
- $v(t)$: velocidad ($\text{m/s}$).
- $x(t)$: desplazamiento ($\text{m}$).

**Lectura:** La aceleración es la segunda derivada temporal de la posición. Medir distancias discretas con barreras infrarrojas y calcular tiempos solo aproxima velocidades medias $\bar{v} = \frac{\Delta x}{\Delta t}$; la doble derivación numérica de señales de posición amplifica catastróficamente el ruido de alta frecuencia.

2. *Transformación a la Segunda Ley de Newton:*

$$\sum F(t) = m \cdot a(t) \Longrightarrow a(t) = \frac{F(t)}{m}$$

donde:
- $F(t)$: fuerza inercial ejercida sobre una masa de prueba ($\text{N}$).
- $m$: masa sísmica calibrada interna ($\text{kg}$).

**Lectura:** Si se integra dentro del sensor una masa conocida $m$, la aceleración se obtiene de forma lineal midiendo la fuerza de reacción mediante un elemento elástico y un transductor piezoeléctrico o capacitivo ($F = k \cdot \Delta x$). Este principio físico gobierna los acelerómetros industriales y MEMS.

### 2.5. La Matriz Morfológica y Confiabilidad Sistémica



![Estructura formal de la matriz morfológica según Pahl & Beitz: subfunciones en filas y principios de solución en columnas](imagenes/CONTROL 1_video_CAP_06_4625s.jpg)



Una máquina se modela como un conjunto de $n$ subfunciones esenciales. Si para la subfunción $i$ se identifican $m_i$ soluciones técnicas, el número total de combinaciones arquitectónicas posibles $N$ es:

$$N = \prod_{i=1}^{n} m_i = m_1 \cdot m_2 \cdot \dots \cdot m_n$$

Para un sistema típico de $n = 10$ subfunciones con $m_i = 4$ soluciones cada una:

$$N = 4^{10} = 1\,048\,576\text{ arquitecturas posibles}$$

El universo del mercado explora menos del $0.01\%$ de este espacio combinatorio. La matriz morfológica permite sintetizar los cuatro conceptos de solución requeridos combinando sistemáticamente trayectorias en la tabla.

<figure class="diagram">
<svg viewBox="0 0 720 220" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#163a6b"/>
    </marker>
  </defs>
  <!-- Table Header -->
  <rect x="20" y="20" width="160" height="35" fill="#163a6b"/>
  <text x="100" y="42" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#ffffff">Subfunción F_i</text>
  <rect x="180" y="20" width="125" height="35" fill="#205493"/>
  <text x="242" y="42" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#ffffff">Solución 1</text>
  <rect x="305" y="20" width="125" height="35" fill="#205493"/>
  <text x="367" y="42" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#ffffff">Solución 2</text>
  <rect x="430" y="20" width="125" height="35" fill="#205493"/>
  <text x="492" y="42" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#ffffff">Solución 3</text>
  <rect x="555" y="20" width="145" height="35" fill="#205493"/>
  <text x="627" y="42" text-anchor="middle" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#ffffff">Solución 4</text>
  
  <!-- Row 1 -->
  <rect x="20" y="55" width="160" height="45" fill="#f4f6f9" stroke="#d0d7de"/>
  <text x="100" y="82" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" fill="#0f294a">F1: Dosificar material</text>
  <rect x="180" y="55" width="125" height="45" fill="#ffffff" stroke="#d0d7de"/>
  <text x="242" y="82" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#333">Tolva vibratoria</text>
  <rect x="305" y="55" width="125" height="45" fill="#ffffff" stroke="#d0d7de" id="c1_1"/>
  <text x="367" y="82" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#333">Tornillo sinfín</text>
  <rect x="430" y="55" width="125" height="45" fill="#ffffff" stroke="#d0d7de"/>
  <text x="492" y="82" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#333">Válvula rotativa</text>
  <rect x="555" y="55" width="145" height="45" fill="#ffffff" stroke="#d0d7de"/>
  <text x="627" y="82" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#333">Pistón neumático</text>

  <!-- Row 2 -->
  <rect x="20" y="100" width="160" height="45" fill="#f4f6f9" stroke="#d0d7de"/>
  <text x="100" y="127" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" fill="#0f294a">F2: Reducir velocidad</text>
  <rect x="180" y="100" width="125" height="45" fill="#ffffff" stroke="#d0d7de"/>
  <text x="242" y="127" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#333">Tren engranes</text>
  <rect x="305" y="100" width="125" height="45" fill="#ffffff" stroke="#d0d7de"/>
  <text x="367" y="127" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#333">Corona-sinfín</text>
  <rect x="430" y="100" width="125" height="45" fill="#ffffff" stroke="#d0d7de"/>
  <text x="492" y="127" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#333">Reductor planetario</text>
  <rect x="555" y="100" width="145" height="45" fill="#ffffff" stroke="#d0d7de"/>
  <text x="627" y="127" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#333">Poleas y correas</text>

  <!-- Row 3 -->
  <rect x="20" y="145" width="160" height="45" fill="#f4f6f9" stroke="#d0d7de"/>
  <text x="100" y="172" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11.5" fill="#0f294a">F3: Cortar empaque</text>
  <rect x="180" y="145" width="125" height="45" fill="#ffffff" stroke="#d0d7de"/>
  <text x="242" y="172" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#333">Cuchilla guillotina</text>
  <rect x="305" y="145" width="125" height="45" fill="#ffffff" stroke="#d0d7de"/>
  <text x="367" y="172" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#333">Cuchilla rotativa</text>
  <rect x="430" y="145" width="125" height="45" fill="#ffffff" stroke="#d0d7de"/>
  <text x="492" y="172" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#333">Hilo caliente térmico</text>
  <rect x="555" y="145" width="145" height="45" fill="#ffffff" stroke="#d0d7de"/>
  <text x="627" y="172" text-anchor="middle" font-family="Segoe UI, Arial" font-size="11" fill="#333">Corte láser</text>

  <!-- Concept Path Overlay -->
  <path d="M 367 77 L 242 122 L 492 167" fill="none" stroke="#d9381e" stroke-width="3" stroke-dasharray="6,4"/>
  <circle cx="367" cy="77" r="6" fill="#d9381e"/>
  <circle cx="242" cy="122" r="6" fill="#d9381e"/>
  <circle cx="492" cy="167" r="6" fill="#d9381e"/>
  <text x="580" y="205" font-family="Segoe UI, Arial" font-size="11.5" font-weight="bold" fill="#d9381e">-- Concepto 1 (Ruta)</text>
</svg>
<figcaption>Estructura de la Matriz Morfológica con trazado de un concepto de solución integral interconectando principios físicos de cada subfunción.</figcaption>
</figure>

**Ley de Confiabilidad en Serie y Penalización por Complejidad:**
En diseño de maquinaria, una solución con menor número de piezas es intrínsecamente superior. Si un ensamble consta de $k$ componentes independientes en serie, cada uno con confiabilidad individual $R_j$, la confiabilidad total del sistema $R_{\text{total}}$ es:

$$R_{\text{total}} = \prod_{j=1}^{k} R_j$$

Si se concibe una máquina con $k = 10$ componentes críticos, cada uno con una probabilidad de supervivencia anual $R_j = 0.90$ ($90\%$):

$$R_{\text{total}} = (0.90)^{10} \approx 0.3487 \Longrightarrow 34.87\%$$

**Lectura:** Solo el $34.87\%$ de las máquinas fabricadas operará un año sin fallas catastróficas. Al añadir grados de libertad redundantes, servomotores, cables y microcontroladores innecesarios, la probabilidad global de falla se dispara.

### 2.6. Matriz Cinemática Bidimensional para Soluciones Multifunción



![Matriz de combinaciones de movimientos relativos 2D entre la base portapiezas y el efector para generar trayectorias complejas sin CNC](imagenes/CONTROL 1_video_CAP_07_4950s.jpg)



**En sencillo:** Antes de justificar un robot manipulador o una mesa CNC multieje con controladores costosos para generar una trayectoria plana, se debe evaluar si el acoplamiento cinemático de dos movimientos básicos genera geométricamente la curva deseada a velocidad constante.

Considere un sistema que requiere trazar un patrón cuadrado o poligonal repetitivo sobre una superficie textil continua:
- Grados de libertad de la tela ($S$): Estacionario ($S_1$), Traslación lineal pura ($S_2$), Oscilación armónica ($S_3$), Rotación ($S_4$), Rotación + Traslación ($S_5$).
- Grados de libertad del cabezal aplicador ($A$): Estacionario ($A_1$), Traslación ($A_2$), Oscilación ($A_3$), Rotación ($A_4$), Rotación + Traslación ($A_5$), Rotación + Oscilación ($A_6$), Oscilación + Traslación ($A_7$).

Como se ilustra en 

![Captura CAP_07](imagenes/CONTROL 1_video_CAP_07_4950s.jpg)

, la combinación cruzada de rotación y traslación en la base con rotación y oscilación en el cabezal ($S_5 \times A_6$) genera naturalmente una trayectoria cuadrada de lazo cerrado:
- **Solución con Control Activo:** Mesa CNC 2D con dos servomotores paso a paso, controladores puente H, fuente de alimentación regulada, encoder óptico y microcontrolador programado con cinemática inversa. Costo elevado, baja confiabilidad por acumulación de piezas electrónicas.
- **Solución Cinemática Pura:** Mecanismo de levas y engranajes mecánicos movidos por un único motor de inducción a velocidad fija. Cero sensores, cero controladores, costo de mantenimiento mínimo y máxima robustez industrial.

---

## 3. Fórmulas, Metodologías y Tablas de Criterios

### 3.1. Filtro Preliminar de Selección (Pahl & Beitz)

Antes de realizar valoraciones cuantitativas, los conceptos sintetizados de la matriz morfológica se someten a un tamiz binario obligatorio. Si un concepto obtiene un solo valor negativo ($-$), queda descartado o debe reformularse:

$$\text{Criterio de pase:} \quad \prod_{l=1}^{6} C_l = 1 \quad (C_l \in \{0, 1\})$$

donde:
- $C_1$: **Compatibilidad física y geométrica:** Los componentes interactúan sin interferencias cinemáticas.
- $C_2$: **Cumplimiento estricto de requerimientos:** Satisface las demandas obligatorias ($\text{Demandas - D}$).
- $C_3$: **Realizabilidad técnica:** Existen procesos de manufactura disponibles.
- $C_4$: **Límite de costos permisibles:** Estimación gruesa dentro del techo presupuestario del proyecto.
- $C_5$: **Seguridad operativa y normativa:** Cumple normas de higiene/seguridad industrial.
- $C_6$: **Competencia técnica del equipo:** El equipo de ingeniería domina las bases teóricas para su dimensionamiento (e.g., descartar soluciones aeroespaciales si no se dominan).

### 3.2. Método de Suma Ponderada (Análisis Costo-Beneficio Técnico)

**En sencillo:** Es un sistema jerárquico de calificación análogo a una rúbrica universitaria detallada. El objetivo global de la máquina se subdivide en un árbol de criterios; cada criterio terminal recibe una ponderación porcentual estricta cuya suma total da el $100\%$.

$$\begin{aligned}
w_i &= \prod_{m=1}^{D} p_{i,m} \\
\sum_{i=1}^{M} w_i &= 1.00 \quad (100\%) \\
V_j &= \sum_{i=1}^{M} w_i \cdot s_{ij}
\end{aligned}$$

donde:
- $w_i$: Peso absoluto normalizado del criterio terminal $i$.
- $p_{i,m}$: Peso relativo asignado en el nivel jerárquico $m$ a lo largo de la rama que conduce al criterio $i$.
- $D$: Profundidad o número de subdivisiones de la rama en el árbol de objetivos.
- $s_{ij}$: Calificación asignada al concepto de solución $j$ en el criterio $i$, en escala estándar de $0$ a $10$ puntos.
- $V_j$: Valor global técnico-económico ponderado del concepto $j$ ($0 \le V_j \le 10$).

**Escala estándar de calificación objetiva ($s_{ij}$ de $0$ a $10$):**

| Puntos ($s_{ij}$) | Equivalencia Técnica Cualitativa | Criterio de Consumo Específico ($g/\text{kWh}$) |
| :---: | :--- | :---: |
| **$0 - 2$** | Insatisfactorio / Deficiente | $> 320$ |
| **$3 - 4$** | Apenas tolerable | $290 - 320$ |
| **$5 - 6$** | Aceptable / Promedio industrial | $260 - 290$ |
| **$7 - 8$** | Bueno / Ventaja competitiva clara | $230 - 260$ |
| **$9 - 10$** | Excelente / Nivel del estado del arte | $< 230$ |

### 3.3. Método de la Norma Alemana VDI 2225

**En sencillo:** La norma VDI 2225 desacopla deliberadamente la evaluación técnica de la evaluación económica para evitar que un costo engañosamente bajo encubra una máquina técnicamente deficiente. Emplea una matriz horizontal sin árbol jerárquico y una escala compacta de $0$ a $4$.

$$\begin{aligned}
X_j &= \frac{\sum_{k=1}^{n_t} s_{t, kj}}{s_{\text{max}} \cdot n_t} = \frac{\sum_{k=1}^{n_t} s_{t, kj}}{4 \cdot n_t} \\
Y_j &= \frac{\sum_{e=1}^{n_e} s_{e, ej}}{s_{\text{max}} \cdot n_e} = \frac{\sum_{e=1}^{n_e} s_{e, ej}}{4 \cdot n_e}
\end{aligned}$$

donde:
- $X_j$: Magnitud de valor técnico del concepto $j$ ($0 \le X_j \le 1.0$).
- $Y_j$: Magnitud de valor económico del concepto $j$ ($0 \le Y_j \le 1.0$).
- $s_{t, kj}$: Nota asignada al criterio técnico $k$ ($s \in \{0, 1, 2, 3, 4\}$).
- $s_{e, ej}$: Nota asignada al criterio de costo $e$ ($s \in \{0, 1, 2, 3, 4\}$).
- $n_t, n_e$: Cantidad total de criterios técnicos y económicos considerados.
- $s_{\text{max}} = 4$: Puntuación máxima por criterio.

**Escala VDI 2225 ($0$ a $4$):**
- $0$: Insatisfactorio (no cumple).
- $1$: Apenas admisible (solución precaria).
- $2$: Suficiente (cumple los requerimientos mínimos).
- $3$: Bueno (económico / técnicamente robusto).
- $4$: Muy bueno / Ideal (óptimo teórico).

### 3.4. Tabla Comparativa de Metodologías de Evaluación

| Atributo de Diseño | Método VDI 2225 | Método Suma Ponderada / Costo-Beneficio |
| :--- | :--- | :--- |
| **Estructura de criterios** | Horizontal, todos los criterios tienen peso idéntico. | Árbol jerárquico multinivel con pesos relativos y absolutos. |
| **Escala de evaluación** | Discreta de $0$ a $4$ puntos. | Cuantitativa de $0$ a $10$ puntos (con tabla de equivalencias físicas). |
| **Tratamiento del costo** | Eje ortogonal independiente ($X$ técnico vs. $Y$ económico). | Integrado como rama ponderada dentro del valor único global. |
| **Perfil de usuario** | Diseñadores de alta experiencia con juicio experto calibrado. | Proyectos formativos y equipos que requieren justificación cuantitativa exhaustiva. |
| **Puntaje en evaluación (PC1)** | Puntaje medio / bajo (método simplificado). | <span class="critico">Puntaje máximo de la rúbrica</span> (requiere desglose riguroso). |

---

## 4. Ejemplos Resueltos Paso a Paso, Implementación y Código de Clase

### 4.1. Ejemplo de Descomposición Funcional y Balance de Flujos

#### Contexto y objetivo
Construir la estructura funcional rigurosa para una máquina cosechadora de papas agrícola, delimitando entradas y salidas según los flujos canónicos de materia ($M$), energía ($E$) y señales ($S$).

#### Datos de frontera
- Materia ($M$): Suelo agrícola con tubérculos enterrados, tallos, piedras y maleza.
- Energía ($E$): Toma de fuerza mecánica del tractor ($PTO$) o sistema hidráulico auxiliar.
- Señales ($S$): Comandos de accionamiento del operario y velocidad de avance.



![Descomposición de funciones para cosechadora de tubérculos: nivel macro (caja negra) y estructura detallada de subfunciones encadenadas](imagenes/CONTROL 1_video_CAP_10_9700s.jpg)



#### Desarrollo metodológico paso a paso
1. **Definición de Caja Negra (Nivel 0):**
   - Entrada: Tubérculos en suelo $+ E_{\text{mec}} + S_{\text{on/off}}$.
   - Salida: Tubérculos limpios recolectados $+ M_{\text{desecho}}$ (tierra suelta, piedras, follaje cortado) $+ E_{\text{disipada}}$.

2. **Crítica técnica a la simplificación excesiva de textos:**
   Como advierte el docente respecto a 

![Captura CAP_10](imagenes/CONTROL 1_video_CAP_10_9700s.jpg)

, esquematizar la cosecha en un único bloque denominado "Cargar espécimen" o "Cosechar" es un error metodológico grave. Una máquina real exige atomizar la acción en subfunciones elementales no reducibles:
   - $F_1$: Excavar y levantar el lecho de tierra con cuchillas de reja en ángulo ($M, E$).
   - $F_2$: Tamizar y fragmentar terrones de suelo mediante faja vibratoria inclinada ($M, E$).
   - $F_3$: Desprender follaje y ramas gruesas mediante rodillos contrarrotativos ($M, E$).
   - $F_4$: Separar piedras y terrones densos por flujo gravimétrico / flotación por aire ($M, E$).
   - $F_5$: Clasificar tubérculos por calibre geométrico mediante cilindro rotatorio perforado ($M, E$).
   - $F_6$: Transportar y almacenar el producto seleccionado en tolva de descarga ($M, E, S$).

3. **Verificación de desechos:**
   Toda materia que ingresa a la máquina y no forma parte del producto final útil debe contar con una subfunción y un canal físico explícito de evacuación continua (descarga de tierra al surco). Prohibido modelar máquinas donde los desechos queden atrapados dentro del volumen de control.

---

### 4.2. Ejemplo Cuantitativo: Evaluación Multicriterio mediante Árbol Ponderado

#### Contexto y objetivo
Se evalúan dos variantes conceptuales de una máquina agrícola motorizada ($C_1$ vs. $C_2$) seleccionadas de la matriz morfológica. Se busca determinar el concepto superior mediante el árbol de ponderación de Pahl & Beitz y analizar el comportamiento frente a empates o valores cercanos.

#### Estructura jerárquica de criterios y asignación de pesos

```
Objetivo Global: Optimización Integral de la Máquina (100%)
├── O1: Eficiencia Económico-Operativa (p_1 = 50%)
│   ├── O1.1: Costos Operativos de Consumibles (p_11 = 67% de O1)
│   │   ├── C_1: Consumo de Combustible [g/kWh] (p_111 = 25% de O1.1)
│   │   └── C_2: Consumo de Aceite/Filtros (p_112 = 75% de O1.1)
│   └── O1.2: Costos de Mantenimiento y Reparación (p_12 = 33% de O1)
│       └── C_3: Accesibilidad mecánica de componentes (p_121 = 100% de O1.2)
├── O2: Rendimiento Mecánico y Ligereza (p_2 = 25%)
│   └── C_4: Relación masa/potencia [kg/kW] (p_21 = 100% de O2)
└── O3: Seguridad Operativa y Factores Humanos (p_3 = 25%)
    └── C_5: Ergonomía de mandos y nivel de ruido (p_31 = 100% de O3)
```

#### Paso 1: Cálculo explícito de los pesos absolutos terminales ($w_i$)

- **Para Criterio 1 ($C_1$ - Consumo de combustible):**

$$w_1 = p_1 \cdot p_{11} \cdot p_{111} = 0.50 \cdot 0.67 \cdot 0.25 = 0.08375 \approx 0.084 \quad (8.4\%)$$

- **Para Criterio 2 ($C_2$ - Consumo de aceite):**

$$w_2 = p_1 \cdot p_{11} \cdot p_{112} = 0.50 \cdot 0.67 \cdot 0.75 = 0.25125 \approx 0.251 \quad (25.1\%)$$

- **Para Criterio 3 ($C_3$ - Accesibilidad de reparación):**

$$w_3 = p_1 \cdot p_{12} \cdot p_{121} = 0.50 \cdot 0.33 \cdot 1.00 = 0.16500 = 0.165 \quad (16.5\%)$$

- **Para Criterio 4 ($C_4$ - Relación masa/potencia):**

$$w_4 = p_2 \cdot p_{21} = 0.25 \cdot 1.00 = 0.25000 = 0.250 \quad (25.0\%)$$

- **Para Criterio 5 ($C_5$ - Ergonomía y ruido):**

$$w_5 = p_3 \cdot p_{31} = 0.25 \cdot 1.00 = 0.25000 = 0.250 \quad (25.0\%)$$

**Verificación de la suma de pesos absolutos:**

$$\sum_{i=1}^{5} w_i = 0.084 + 0.251 + 0.165 + 0.250 + 0.250 = 1.000 \quad (100.0\%)$$

> [Nota de verificación: En la exposición verbal de clase, el docente redondea la multiplicación de $0.50 \times 0.67 \times 0.25$ directamente a $9\%$ ($0.09$) para agilizar la explicación en pizarra. El valor analítico exacto es $0.08375$ ($8.375\%$). Se trabaja aquí con los pesos rigurosos calculados para máxima precisión técnica.]

#### Paso 2: Datos experimentales / estimados y conversión a nota ($0 - 10$)

Se evalúan dos variantes:
- **Variante 1 ($C_1$):** Motor diésel de inyección directa de alta gama con tren de engranajes epicicloidal.
- **Variante 2 ($C_2$):** Motor térmico convencional con transmisión mixta correa-cadena.

| Criterio Terminal ($i$) | Magnitud Física / Característica | Calificación $s_{i1}$ ($C_1$) | Calificación $s_{i2}$ ($C_2$) |
| :--- | :--- | :---: | :---: |
| **$C_1$: Combustible** | $C_1: 240\,\text{g/kWh}$ (Nota 8); $C_2: 285\,\text{g/kWh}$ (Nota 5) | $8.0$ | $5.0$ |
| **$C_2$: Aceite** | $C_1$: Sistema sellado (Nota 7); $C_2$: Consumo estándar (Nota 6) | $7.0$ | $6.0$ |
| **$C_3$: Mantenimiento** | $C_1$: Carcasa densa y compleja (Nota 4); $C_2$: Amplio espacio (Nota 8) | $4.0$ | $8.0$ |
| **$C_4$: Masa/Potencia** | $C_1: 1.7\,\text{kg/kW}$ (Nota 9); $C_2: 2.6\,\text{kg/kW}$ (Nota 5) | $9.0$ | $5.0$ |
| **$C_5$: Ergonomía** | $C_1$: Aislamiento elastomérico (Nota 8); $C_2$: Montaje rígido (Nota 6) | $8.0$ | $6.0$ |

#### Paso 3: Cálculo paso a paso de la nota global ponderada ($V_j$)

- **Para la Variante 1 ($V_1$):**

$$\begin{aligned}
V_1 &= (0.084 \cdot 8.0) + (0.251 \cdot 7.0) + (0.165 \cdot 4.0) + (0.250 \cdot 9.0) + (0.250 \cdot 8.0) \\
V_1 &= 0.672 + 1.757 + 0.660 + 2.250 + 2.000 \\
V_1 &= 7.339 \quad (\text{sobre } 10)
\end{aligned}$$

- **Para la Variante 2 ($V_2$):**

$$\begin{aligned}
V_2 &= (0.084 \cdot 5.0) + (0.251 \cdot 6.0) + (0.165 \cdot 8.0) + (0.250 \cdot 5.0) + (0.250 \cdot 6.0) \\
V_2 &= 0.420 + 1.506 + 1.320 + 1.250 + 1.500 \\
V_2 &= 5.996 \approx 6.00 \quad (\text{sobre } 10)
\end{aligned}$$

#### Paso 4: Análisis de Dispersión y Resolución de Empates (Perfil de Valor)



![Comparación de perfiles de valor y dispersión de criterios entre dos conceptos con puntajes similares](imagenes/CONTROL 1_video_CAP_08_9500s.jpg)



Suponga un escenario donde dos variantes alcanzan exactamente el mismo promedio ponderado global ($V_A = V_B = 6.00$):
- **Variante A:** Calificaciones por criterio: $\{s_{iA}\} = [10,\, 2,\, 2,\, 10,\, 6]$. Presenta desempeños sobresalientes en dos aspectos, pero calificaciones pésimas ($2/10$) en mantenimiento y consumo.
- **Variante B:** Calificaciones por criterio: $\{s_{iB}\} = [6,\, 6,\, 6,\, 6,\, 6]$. Presenta desempeño uniforme y equilibrado.

**Criterio de Selección:**
<span class="critico">Se debe seleccionar obligatoriamente la Variante B (más balanceada).</span>
Una calificación de $2/10$ representa un **punto débil crítico (*fatal flaw*)** que comprometerá el producto final en campo (fallas recurrentes de mantenimiento o costos operativos inadmisibles para el cliente), riesgo que no compensa el puntaje perfecto de otros parámetros.

---

### 4.3. Implementación Computacional: Script de Evaluación Multicriterio

A continuación se presenta un script completo en MATLAB para calcular de forma automatizada las notas globales, verificar la normalización de pesos y graficar los diagramas de barras comparativos de dispersión para identificar puntos débiles.

```matlab
% SCRIPT: evaluacion_conceptos_multicriterio.m
% Objetivo: Evaluar 4 conceptos de solución mediante suma ponderada y
%           generar el perfil de varianza para detección de puntos débiles.

clear; clc; close all;

%% 1. Definición de Criterios y Pesos del Árbol Jerárquico
criterios = {'C1: Combustible', 'C2: Aceite', 'C3: Mantenibilidad', ...
             'C4: Masa/Potencia', 'C5: Ergonomía'};
         
% Pesos absolutos terminales calculados del árbol (deben sumar 1.0)
w = [0.084; 0.251; 0.165; 0.250; 0.250];

% Verificación de normalización
tolerancia = 1e-4;
assert(abs(sum(w) - 1.0) < tolerancia, 'Error: Los pesos no suman el 100%.');

%% 2. Matriz de Calificaciones (Filas: Criterios, Columnas: Variantes 1 a 4)
% Escala de calificación: 0 a 10 puntos
S = [ 8.0,  5.0,  9.0,  6.0;   % C1: Combustible
      7.0,  6.0,  4.0,  6.0;   % C2: Aceite
      4.0,  8.0,  2.0,  7.0;   % C3: Mantenibilidad (C3 tiene un punto débil en V3)
      9.0,  5.0,  8.0,  6.0;   % C4: Masa/Potencia
      8.0,  6.0,  7.0,  6.0];  % C5: Ergonomía

[num_criterios, num_variantes] = size(S);

%% 3. Cálculo de la Suma Ponderada
% V_j = sum(w_i * s_ij)
V = zeros(1, num_variantes);
for j = 1:num_variantes
    V(j) = sum(w .* S(:, j));
end

%% 4. Despliegue de Resultados en Consola
fprintf('========================================================\n');
fprintf('  RESULTADOS DE EVALUACIÓN MULTICRITERIO DE CONCEPTOS   \n');
fprintf('========================================================\n');
for j = 1:num_variantes
    varianza_j = var(S(:, j));
    min_nota_j = min(S(:, j));
    fprintf('Variante %d -> Nota Global: %.3f / 10 | Varianza: %.2f | Nota Mín: %.1f\n', ...
            j, V(j), varianza_j, min_nota_j);
end
fprintf('--------------------------------------------------------\n');
[mejor_nota, idx_mejor] = max(V);
fprintf('Variante recomendada preliminarmente por puntaje: Variante %d (%.3f)\n', ...
        idx_mejor, mejor_nota);

%% 5. Generación del Perfil de Valor Gráfico (Detección de Puntos Débiles)
figure('Color', [1 1 1], 'Position', [150 150 850 450]);
bar_handle = bar(S, 'grouped');
grid on;
ylim([0 10.5]);
xlabel('Criterios de Evaluación', 'FontSize', 11, 'FontWeight', 'bold');
ylabel('Calificación Parcial (0 a 10)', 'FontSize', 11, 'FontWeight', 'bold');
title('Perfil de Valor por Variante para Identificación de Puntos Débiles', ...
      'FontSize', 13, 'FontWeight', 'bold');
set(gca, 'XTickLabel', criterios, 'FontSize', 10);
legend({'Variante 1', 'Variante 2', 'Variante 3', 'Variante 4'}, ...
       'Location', 'northeastoutside');

% Resaltar umbral crítico de rechazo (Notas < 3.0)
yline(3.0, '--r', 'Umbral de Punto Débil Crítico (Pahl & Beitz)', ...
      'LineWidth', 1.8, 'LabelHorizontalAlignment', 'left');
```

#### Cómo funciona este código paso a paso:
1. **Definición y aserción de pesos:** Se almacena el vector columna `w` con los pesos terminales. El comando `assert` asegura computacionalmente que la suma de pesos total sea estrictamente $1.000$ antes de ejecutar cualquier cálculo.
2. **Matriz de notas:** La matriz bidimensional `S` centraliza las calificaciones de todas las variantes en las mismas filas de criterios, facilitando operaciones vectorizadas.
3. **Cálculo matricial:** La operación `sum(w .* S(:, j))` realiza el producto interno ponderado para cada columna en un solo ciclo rápido de ejecución.
4. **Cálculo de métricas de riesgo:** Se calcula la varianza muestral `var(S(:, j))` y la nota mínima `min(S(:, j))`. Si una variante con nota alta presenta una calificación $< 3.0$, la línea roja de referencia en la gráfica alerta inmediatamente al proyectista sobre la existencia de un riesgo inaceptable de diseño.

---

## 5. Puntos Críticos del Profesor, Errores Comunes y Tips de Examen/Laboratorio

1. **PROHIBICIÓN de bocetos tipo caja negra o componentes aislados:**
   - *Error recurrente:* Dibujar un reductor de velocidad como un rectángulo con el texto "Reductor" adentro, o dibujar un engranaje flotando en el aire.
   - *Exigencia técnica:* El boceto de la matriz morfológica debe evidenciar el mecanismo interno (tren de engranajes con ejes, cojinetes y relación de transmisión identificable, o tornillo sinfín-corona). La solución debe mostrarse como un conjunto funcional autónomo, no como una máquina completa ajena donde el docente deba adivinar qué parte corresponde a la función.
2. **Uso inaceptable de Brazos Robóticos y Drones como comodines:**
   - *Penalización severa:* Asignar como solución a una simple función de desplazamiento unidireccional ($X$) un "brazo robótico antropomórfico" o un "dron de carga".
   - *Regla:* Las soluciones multifunción solo se admiten si el grupo presenta previamente la matriz de combinación cinemática 2D demostrando que un mecanismo pasivo no resuelve el requerimiento. La simplicidad mecánica prima sobre la complejidad mecatrónica.
3. **Error conceptual en el alcance del análisis Costo-Beneficio:**
   - *Error común detectado:* Diseñar una matriz morfológica con 10 subfunciones y pretender ejecutar el método de evaluación de 40 tablas costo-beneficio para calificar cada principio individual.
   - *Procedimiento correcto:* La matriz costo-beneficio se aplica **única y exclusivamente a los 4 conceptos de solución finales integrados** (las 4 máquinas candidatas).
4. **Estimación gruesa de costos vs. Precio de venta:**
   - El precio de venta comercial incluye gastos de marketing, distribución, garantías y margen corporativo (que suele ser entre $3$ y $4$ veces el costo directo de fabricación). En la fase de diseño conceptual solo se estima el costo de materiales principales y mecanizados gruesos, agregando un factor de contingencia del $+10\%$ al $+15\%$ para pernos, cableados y elementos menores.
5. **Criterio de desempate:**
   En exámenes y sustentaciones, si dos variantes empatan en nota final, responder que "es indiferente elegir cualquiera" anula el puntaje de la pregunta. La respuesta correcta exige sustentar la elección de la **variante más homogénea y balanceada** para minimizar el riesgo de falla por puntos débiles.

---

## Anexo: Entregables, Rúbrica y Fechas

1. **Entregables obligatorios para la Evaluación Práctica (PC1 - Semana 5):**
   - **Lista de Requerimientos estructurada:** Especificaciones cuantificadas con tolerancias y clasificación obligatoria en Demandas ($\text{D}$) y Deseos ($\text{W}$).
   - **Estructura Funcional detallada:** Diagrama de bloques sin simplificaciones excesivas, con balance completo de materia, energía y señal (incluyendo la descarga explícita de desechos).
   - **Matriz Morfológica:** Mínimo 4 principios de solución por subfunción, representados mediante bocetos gráficos o diagramas vectoriales transparentes donde se aprecie la operación interna.
   - **Cuatro Conceptos de Solución Integrados:** Combinación formal de rutas sobre la matriz morfológica.
   - **Filtro Preliminar y Evaluación Multicriterio:** Aplicación obligatoria del método de suma ponderada con desglose jerárquico del árbol de criterios y escala justificada cuantitativamente.

2. **Rúbrica técnica de ponderación (Criterio docente):**

| Nivel de Desempeño | Método VDI 2225 (Horizontal) | Método Costo-Beneficio (Árbol Ponderado) |
| :---: | :---: | :---: |
| **Puntaje Obtenible** | Calificación media o baja (método simplificado). | <span class="critico">Puntaje máximo de la rúbrica (100% de la nota).</span> |
| **Requisito Técnico** | Desacoplamiento explícito de nota técnica ($X$) y económica ($Y$). | Árbol con pesos relativos, pesos absolutos normalizados y escalas físicas tabuladas. |