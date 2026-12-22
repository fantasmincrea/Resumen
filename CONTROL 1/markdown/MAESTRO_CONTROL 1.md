# Resumen Maestro y Formulario Completo: Metodología de Diseño Sistemático, Síntesis Morfológica y Evaluación Multicriterio (Control 1 / Diseño Mecatrónico)

---

## Bloque 1: Arquitectura Funcional, Balance de Flujos y Marco Sistemático

### 1. Qué es e intuición ("En sencillo")
El diseño en ingeniería mecatrónica y de control aborda problemas mal condicionados (*ill-defined problems*), donde se conoce la necesidad global pero no la topología interna de la máquina. El diseño sistemático (normas **VDI 2221**, **VDI 2225** y metodología de **Pahl & Beitz**) sustituye la intuición no estructurada por un proceso determinista:
1. Convertir la necesidad en una **Caja Negra (Nivel 0)** que procesa flujos universales: **Energía ($E$)**, **Materia ($M$)** y **Señales ($S$)**.
2. Descomponer la caja negra en una red encadenada de **subfunciones atómicas** (operaciones unitarias elementales e irreducibles).
3. Asignar principios físicos de solución a cada subfunción para sintetizar arquitecturas completas sin sesgos tempranos.

```
Lista de Exigencias (Demandas/Deseos) ➔ Caja Negra (Nivel 0) ➔ Estructura de Subfunciones (Flujos E, M, S) ➔ Matriz Morfológica ➔ Conceptos de Solución ➔ Evaluación Multicriterio
```

### 2. Clasificación de Exigencias del Proyecto
- **Demandas ($D$):** Requisitos de obligado cumplimiento, medibles y binarios (pasa/no pasa). Si una alternativa incumple una sola demanda (por ejemplo: masa $m \le 45\text{ kg}$, alimentación monofásica $220\text{ V AC}$ a $60\text{ Hz}$ o grado de protección hermética $\text{IP}65$), queda automáticamente descalificada.
- **Deseos ($W$):** Metas de optimización que admiten gradación continua (por ejemplo: minimizar consumo energético, maximizar la accesibilidad de mantenimiento o reducir el nivel sonoro). Se ponderan cuantitativamente en la evaluación multicriterio.

### 3. Modelo Canónico de Flujos y Principio de Conservación
Dentro del volumen de control de la máquina, los flujos deben cumplir las leyes de conservación física:

$$\sum \dot{M}_{\text{in}} = \sum \dot{M}_{\text{out}}, \qquad \sum \dot{E}_{\text{in}} = \sum \dot{E}_{\text{out}} + \dot{E}_{\text{disipada}}$$

- **Flujo de Materia ($M$):** Materia prima entrante, producto transformado, subproductos y desechos continuos.
  - *Regla de diseño de desechos:* Todo material residual (virutas, tierra, tallos, fluidos sobrantes) requiere una subfunción física explícita de recolección y un canal de evacuación continua hacia el exterior. Prohibido modelar sistemas donde el residuo quede confinado internamente sin salida definida.
- **Flujo de Energía ($E$):** Potencia eléctrica, mecánica (torque y velocidad angular), hidráulica, neumática o térmica. Toda energía introducida que no se traduce en trabajo útil debe balancearse como calor disipado o vibración.
- **Flujo de Señales ($S$):** Consignas del operario (botones pulsadores, potenciómetros), variables físicas censadas (temperatura, presión, posición), interfaces de comunicación de bus de campo y órdenes lógicas de control hacia los actuadores.

### 4. Cuadro Comparativo de Descomposición Funcional

| Nivel de Abstracción | Contenido | Errores Frecuentes | Regla de Validación |
| :--- | :--- | :--- | :--- |
| **Caja Negra (Nivel 0)** | Función global de la máquina; entradas y salidas globales de $E, M, S$. | Incorporar marcas comerciales o tipos de actuador específicos (ej. "Motor Siemens"). | No debe contener componentes físicos; solo verbos funcionales en infinitivo. |
| **Descomposición Macro** | Bloques funcionales agrupados por etapas principales del proceso. | Fusionar múltiples etapas en un único bloque ambiguo (ej. "Cosechar espécimen"). | Cada bloque debe representar un cambio de estado termodinámico, mecánico o químico claro. |
| **Estructura Atómica** | Subfunciones elementales de un solo paso cinemático, térmico o eléctrico. | Subfunciones vacías sin flujo de salida o residuos atrapados sin canal de evacuación. | Cada subfunción procesa al menos un flujo ($E, M$ o $S$) de forma físicamente autónoma. |

---

## Bloque 2: Métodos de Exploración Técnica e Ideación de Soluciones

### 1. Qué es e intuición ("En sencillo")
Para materializar cada subfunción elemental con un principio físico y geométrico concreto, no se recurre a la memoria individual. Se explora el espacio de diseño mediante cuatro fuentes: **búsqueda convencional** (literatura, normas, catálogos y patentes), **biomimética** (principios físicos depurados por selección natural), **métodos discursivos** (deducción analítica desde leyes físicas) y **métodos intuitivos estructurados** (dinámicas grupales desprovistas de sesgos jerárquicos).

### 2. Métodos Convencionales: Literatura, Catálogos y Patentes

#### Niveles de Madurez Tecnológica ($\text{TRL}$) y Fuentes
- **Papers de investigación primaria ($\text{TRL} \le 4$):** Pruebas de concepto a escala de laboratorio. Riesgo elevado; no recomendados para maquinaria de despliegue industrial inmediato.
- **Review Papers y Surveys:** Consolidados del estado del arte que comparan familias de tecnologías y permiten identificar tendencias emergentes.
- **Manuales técnicos clásicos (Machinery's Handbook, Shigley, Pahl & Beitz):** Principios consolidados y fórmulas analíticas probadas; no reflejan límites comerciales recientes.
- **Catálogos de distribuidores industriales (ej. Digi-Key, RS Components, Festo):** Fuente indispensable para el diseño mecatrónico real. Revelan restricciones comerciales críticas:
  - *Directiva RoHS:* Restricción de sustancias peligrosas (plomo, cadmio, mercurio) en electrónica.
  - *Grados de protección IP:* Resistencia a penetración de sólidos y agua según IEC 60529.
  - *Buses de campo industriales:* Compatibilidad con IO-Link, Modbus, PROFINET o CANopen.
- **Bases de patentes (Google Patents, Espacenet, WIPO):** Revelan la arquitectura cinemática interna de máquinas comerciales.
  - *Regla de examen:* Las búsquedas en patentes deben realizarse usando **términos funcionales genéricos** (ej. "aparato dosificador volumétrico de desplazamiento positivo rotativo") y nunca nombres de marcas o marcas registradas.

### 3. Biónica y Transferencia Analógica
La evolución biológica optimiza estructuras y geometrías para minimizar esfuerzos y disipación de energía:

#### Mitigación de Gradientes de Presión Dinámica (Halcón Peregrino $\to$ Toberas)
El halcón (*Falco peregrinus*) en picada a $v > 300\text{ km/h}$ mitiga la presión dinámica de choque mediante protuberancias óseas cónicas en sus orificios nasales:

$$q = \frac{1}{2} \rho v^2$$

- $q$: Presión dinámica sobre el orificio ($\text{Pa}$ o $\text{N/m}^2$).
- $\rho$: Densidad del fluido ($\text{kg/m}^3$).
- $v$: Velocidad relativa respecto al fluido ($\text{m/s}$).

*Aplicación:* Atenuación de ondas de compresión y diseño de tomas de admisión en reactores supersónicos.

#### Retraso del Desprendimiento de Capa Límite (Ballena Jorobada $\to$ Palas Eólicas)
Los tubérculos cóncavos en el borde de ataque de las aletas pectorales de la ballena jorobada generan vórtices contrarrotativos que energizan la capa límite, retrasando la entrada en pérdida aerodinámica (*stall*) a ángulos de ataque elevados. Aumenta el par a bajas velocidades de viento en aerogeneradores.

#### Transición de Impedancia Acústica (Martín Pescador $\to$ Tren Bala Shinkansen)
La geometría de cuña hidrodinámica del pico del martín pescador penetra la discontinuidad aire-agua sin generar frentes de compresión bruscos. Su traslación al frontal del tren bala japonés eliminó el estampido sónico (*tunnel boom*) producido al ingresar a túneles a más de $300\text{ km/h}$.

#### Mapeo Analógico entre Dominios Disímiles
Cuando no existe una máquina comercial para un producto particular (ej. cosecha de un tubérculo nativo específico), la función se mapea a procesos agrícolas o industriales equivalentes (ej. cosechadoras de maní o dosificadoras de sachets viscosos).

### 4. Métodos Discursivos: Deducción Analítica desde Principios Físicos
Consiste en descomponer la variable deseada en magnitudes medibles o producibles mediante ecuaciones gobernantes:

#### Medición Inercial de Aceleración
- *Definición cinemática directa:*
  $$a(t) = \frac{d^2 x(t)}{dt^2}$$
  Medir posición discreta $x(t)$ y derivar numéricamente dos veces amplifica catastrophicamente el ruido de alta frecuencia: si $x(t) = x_0 \sin(\omega t) + \epsilon \sin(\omega_n t)$, su segunda derivada es $\ddot{x}(t) = -\omega^2 x_0 \sin(\omega t) - \omega_n^2 \epsilon \sin(\omega_n t)$, donde $\omega_n^2 \gg 1$.
- *Transformación discursiva (Segunda Ley de Newton):*
  $$\sum F = m \cdot a \implies a = \frac{F}{m}$$
  - $F$: Fuerza de reacción inercial sobre una masa de prueba ($\text{N}$).
  - $m$: Masa sísmica constante calibrada ($\text{kg}$).
  - $a$: Aceleración lineal del sistema ($\text{m/s}^2$).

Instrumentando la masa de prueba con una celda piezoeléctrica o un resorte y sensor capacitivo ($F = k \cdot \Delta x$), la aceleración se obtiene como una señal de fuerza proporcional, limpia y de ancho de banda elevado.

#### Medición Indirecta de Viscosidad Dinámica
A partir de la Ley de Newton de la viscosidad:

$$\tau = \mu \frac{dv}{dy} \implies \mu = \frac{\tau}{\frac{dv}{dy}} = \frac{T / (2\pi R^2 L)}{\omega R / h}$$

- $\tau$: Esfuerzo cortante inducido en el fluido ($\text{Pa}$).
- $\mu$: Viscosidad dinámica del fluido ($\text{Pa}\cdot\text{s}$).
- $\frac{dv}{dy}$: Gradiente de velocidad transversal ($\text{s}^{-1}$).
- $T$: Par torsional resistente medido en el eje ($\text{N}\cdot\text{m}$).
- $\omega$: Velocidad angular impuesta al cilindro concéntrico ($\text{rad/s}$).
- $R, L, h$: Radio del cilindro, longitud de inmersión y holgura anular ($\text{m}$).

### 5. Métodos Intuitivos Estructurados

| Método | Participantes y Dinámica | Reglas Cardinales | Aplicación Recomendada |
| :--- | :--- | :--- | :--- |
| **Brainstorming** | $5$ a $15$ personas; sesión de $30 - 45\text{ min}$. | Prohibición absoluta de críticas durante la emisión; libre asociación; enfoque multidisciplinario. | Generación divergente inicial de ideas sin restricciones. |
| **Método 6-3-5** | $6$ integrantes; $3$ ideas por hoja; $5$ rondas de rotación ($5\text{ min}$ cada una). | Silencio estricto; cada participante complementa, refina o recombina las $3$ ideas previas. | Genera $108$ propuestas en $30\text{ min}$; neutraliza a líderes dominantes. |
| **Método de la Galería** | Sesión gráfica individual ($15\text{ min}$) seguida de exposición mural simultánea. | Dibujos esquemáticos visibles a distancia; discusión colectiva abierta; ronda de rediseño. | Síntesis de ensambles mecánicos, bastidores y cinemáticas. |
| **Método Delphi** | Panel de expertos externos anónimos; rondas sucesivas de cuestionarios. | Moderador neutral compila y reenvía resúmenes estadísticos entre rondas sin identificar fuentes. | Estimación preliminar de viabilidad técnica, costos futuros y riesgos no comerciales. |
| **Sinéctica (Gordon)** | Grupo de trabajo interdisciplinario guiado por un facilitador. | Empleo obligatorio de analogías procedentes de **campos no técnicos ni médicos**; extrañamiento de lo cotidiano. | Desbloqueo conceptual frente a cuellos de botella técnicos insolubles con lógica convencional. |

---

## Bloque 3: Síntesis de Conceptos, Matriz Morfológica y Cinemática Acoplada

### 1. Qué es e intuición ("En sencillo")
La **Matriz Morfológica de Zwicky** organiza en filas las subfunciones elementales y en columnas los principios de solución identificados. Un **Concepto de Solución** es una trayectoria que selecciona exactamente un principio de solución por fila. 

En diseño mecatrónico riguroso, la matriz morfológica exige **bocetos esquemáticos con visualización cinemática interna** (engranajes, levas, cilindros, tornillos sinfín) y rechaza cajas negras o bloques funcionales vacíos.

### 2. Espacio Combinatorio y Confiabilidad Sistémica
Si un sistema se divide en $n$ subfunciones elementales y para la subfunción $i$ existen $m_i$ principios de solución viables, el número total de arquitecturas posibles $N$ es:

$$N = \prod_{i=1}^{n} m_i = m_1 \cdot m_2 \cdot \dots \cdot m_n$$

Para $n = 10$ subfunciones con $m_i = 4$ opciones cada una:

$$N = 4^{10} = 1\,048\,576\text{ combinaciones teóricas}$$

#### Ley de Confiabilidad en Serie y Penalización por Complejidad
Para un sistema donde la falla de cualquier componente detiene la operación completa (arquitectura funcional en serie de componentes estocásticamente independientes):

$$R_{sys} = \prod_{j=1}^{k} R_j$$

Si todos los componentes presentan una confiabilidad media idéntica $R_j = R$:

$$R_{sys} = R^k$$

- $R_{sys}$: Confiabilidad global del sistema ($0 \le R_{sys} \le 1.0$, adimensional).
- $R_j$: Confiabilidad individual del componente $j$ durante el ciclo operativo ($0 \le R_j \le 1.0$).
- $k$: Número total de componentes críticos conectados en serie funcional.

#### Análisis Cuantitativo de Degradación
Si cada componente tiene una confiabilidad de $R = 0.90$ ($90\%$ de probabilidad de completar el ciclo sin fallar):
- Sistema mecánico simplificado e integrado ($k = 3$ componentes en serie):
  $$R_{sys} = 0.90^3 = 0.7290 \implies 72.90\%$$
- Sistema sobrediseñado con servomotores y electrónica redundante ($k = 10$ elementos en serie):
  $$R_{sys} = 0.90^{10} \approx 0.3487 \implies 34.87\%$$

*Conclusión técnica:* Añadir sensores, actuadores motorizados, cableado y controladores innecesarios incrementa los puntos de falla y reduce a la mitad la disponibilidad operativa real de la máquina.

### 3. Matriz Cinemática Bidimensional de Movimientos Relativos
Antes de seleccionar un brazo robótico o una mesa CNC multieje para trazar patrones geométricos planos, se evalúa el acoplamiento cinemático pasivo de movimientos relativos entre el bastidor portapiezas y el efector final:

$$\mathbf{M}_{\text{relativo}} = \mathbf{T}_{\text{pieza}} \times \mathbf{T}_{\text{herramienta}}$$

- **Grados de libertad de la pieza/base ($S$):** Estacionario ($S_1$), Traslación rectilínea ($S_2$), Oscilación armónica ($S_3$), Rotación pura ($S_4$), Rotación + Traslación ($S_5$).
- **Grados de libertad de la herramienta/cabezal ($A$):** Estacionario ($A_1$), Traslación ($A_2$), Oscilación ($A_3$), Rotación ($A_4$), Rotación + Traslación ($A_5$), Rotación + Oscilación ($A_6$), Oscilación + Traslación ($A_7$).

#### Comparación: Control Activo vs. Acoplamiento Pasivo

| Criterio | Solución con Control Activo (Mesa CNC / Robot 2D) | Solución Cinemática Pasiva Acoplada ($S_5 \times A_6$) |
| :--- | :--- | :--- |
| **Actuación** | Múltiples servomotores / motores paso a paso dedicados. | Un único motor de inducción asíncrono a velocidad constante. |
| **Arquitectura de Control** | Drivers puente H, encoder óptico, interpolador CNC, PLC/DSP. | Mecanismo de levas conjugadas y trenes de engranajes mecánicos. |
| **Confiabilidad ($R_{sys}$)** | Baja (elevado número de componentes electrónicos y sensores en serie). | Muy alta (bajo número de componentes mecánicos robustos). |
| **Costo de Inversión** | Elevado en controladores, fuentes de alimentación y encoders. | Reducido a manufactura mecánica convencional en taller. |
| **Mantenimiento** | Requiere técnicos especializados en electrónica y software. | Mantenimiento estándar de lubricación y cojinetes mecánicos. |

---

## Bloque 4: Filtros de Viabilidad y Evaluación Multicriterio

### 1. Qué es e intuición ("En sencillo")
De las millones de trayectorias posibles en la matriz morfológica, se descartan combinaciones absurdas o técnicamente incompatibles mediante un **Filtro Preliminar Booleano (Pahl & Beitz)** para obtener 4 conceptos de solución coherentes.

Luego, se evalúan cuantitativamente los conceptos seleccionados usando dos métodos complementarios:
- **Norma VDI 2225:** Desacopla la puntuación en un eje técnico ($X$) y un eje económico ($Y$), en escala de $0$ a $4$, sin pesos jerárquicos.
- **Método de Suma Ponderada Jerárquica:** Descompone las metas en un árbol de objetivos, asignando ponderaciones terminales cuya suma da exactamente $1.00$ ($100\%$) y evaluando de $0$ a $10$. Los empates se resuelven mediante el perfil de varianza.

### 2. Filtro Preliminar Booleano de Viabilidad (Pahl & Beitz)
Cada concepto sintetizado debe satisfacer de forma obligatoria las seis compuertas booleanas:

$$\text{Pase Conceptual} = \prod_{l=1}^{6} C_l = 1 \qquad (C_l \in \{0, 1\})$$

1. **$C_1$ - Compatibilidad Física y Cinemática:** Los principios de solución seleccionados pueden acoplarse físicamente sin interferencias geométricas ni desacoples de flujo.
2. **$C_2$ - Cumplimiento de Demandas ($D$):** Cumple estrictamente todos los requerimientos obligatorios de la lista de exigencias.
3. **$C_3$ - Realizabilidad Técnica:** Existen tecnologías de manufactura y materiales comercialmente disponibles para su fabricación local o importación dentro del plazo del proyecto.
4. **$C_4$ - Costo Admisible Preliminar:** La estimación gruesa de componentes comerciales y horas de taller no rebasa el techo presupuestal asignado.
5. **$C_5$ - Seguridad Operativa y Normativa:** Cumple con las directivas de seguridad para operadores, higiene y medio ambiente.
6. **$C_6$ - Competencia Técnica del Equipo:** El equipo de ingeniería domina las herramientas teóricas y computacionales requeridas para el modelado, dimensionamiento y puesta en marcha del concepto.

### 3. Formulación del Método de Suma Ponderada Jerárquica

#### Deducción del Peso Global Terminal ($g_i$)
A partir de un árbol jerárquico de objetivos con $L$ niveles de profundidad:

$$g_i = \prod_{k=1}^{L} w_{i, k}, \qquad \sum_{i=1}^{M} g_i = 1.00 \quad (100\%)$$

- $g_i$: Peso absoluto normalizado del criterio terminal $i$.
- $w_{i, k}$: Peso relativo asignado en el nivel jerárquico $k$ a lo largo de la rama del criterio $i$ ($\sum w = 1.00$ en cada bifurcación).
- $M$: Número total de criterios terminales del árbol.

#### Calificación Ponderada Global ($V_j$)

$$V_j = \sum_{i=1}^{M} g_i \cdot p_{ij}$$

- $V_j$: Calificación técnica global ponderada del concepto $j$ ($0 \le V_j \le 10$).
- $p_{ij}$: Calificación puntual asignada al concepto $j$ en el criterio terminal $i$ ($0 \le p_{ij} \le 10$).

#### Tabla de Calificación Objetiva de Criterios (Ejemplo: Consumo Específico)

| Calificación ($p_{ij}$) | Equivalencia Técnica Cualitativa | Consumo Específico ($g/\text{kWh}$) |
| :---: | :--- | :---: |
| **$0 - 2$** | Insatisfactorio / Deficiente / Crítico | $> 320$ |
| **$3 - 4$** | Apenas tolerable / Por debajo de la media | $290 - 320$ |
| **$5 - 6$** | Aceptable / Promedio de la industria | $260 - 290$ |
| **$7 - 8$** | Bueno / Clara ventaja de diseño | $230 - 260$ |
| **$9 - 10$** | Excelente / Nivel del estado del arte | $< 230$ |

### 4. Formulación de la Norma Alemana VDI 2225
La norma VDI 2225 evalúa criterios sin ponderación diferenciada y proyecta el resultado sobre un diagrama técnico-económico bidimensional:

$$x_j = \frac{\sum_{k=1}^{n_t} s_{t, kj}}{s_{\text{max}} \cdot n_t} = \frac{\sum_{k=1}^{n_t} s_{t, kj}}{4 \cdot n_t}, \qquad y_j = \frac{\sum_{e=1}^{n_e} s_{e, ej}}{s_{\text{max}} \cdot n_e} = \frac{\sum_{e=1}^{n_e} s_{e, ej}}{4 \cdot n_e}$$

- $x_j$: Coeficiente de valor técnico normalizado ($0 \le x_j \le 1.0$, adimensional).
- $y_j$: Coeficiente de valor económico normalizado ($0 \le y_j \le 1.0$, adimensional).
- $s_{t, kj}, s_{e, ej}$: Puntuaciones asignadas en la escala discreta $\{0, 1, 2, 3, 4\}$.
- $n_t, n_e$: Número total de criterios técnicos y de costos evaluados.
- $s_{\text{max}} = 4$: Puntuación máxima por criterio.

**Escala de Valoración VDI 2225:**
- $0$: Insatisfactorio (no cumple los requisitos mínimos).
- $1$: Apenas admisible (solución precaria o riesgosa).
- $2$: Suficiente (cumple los requerimientos estándares del mercado).
- $3$: Bueno (ventajoso técnica o económicamente).
- $4$: Ideal / Excelente (óptimo teórico alcanzable).

### 5. Cuadro Comparativo entre Metodologías de Selección

| Parámetro de Diseño | Método VDI 2225 | Suma Ponderada Jerárquica (Costo-Beneficio) |
| :--- | :--- | :--- |
| **Estructura de Criterios** | Horizontal; asignación de peso unitario uniforme a todos los criterios. | Árbol jerárquico multinivel con pesos relativos normalizados ($\sum g_i = 1$). |
| **Escala de Notas** | Discreta y cerrada de $0$ a $4$ puntos. | Semicontinua de $0$ a $10$ puntos con tablas de equivalencias físicas. |
| **Evaluación del Costo** | Desacoplada en eje ortogonal independiente ($x$ técnico vs. $y$ económico). | Integrada como rama ponderada o contrastada como ratio global $V/C$. |
| **Complejidad y Tiempo** | Rápido, de evaluación cualitativa en fases conceptuales tempranas. | Riguroso y cuantitativo; requerido en la justificación formal de proyectos. |
| **Visualización** | Plano de dispersión 2D hacia la coordenada ideal $(1.0, 1.0)$. | Índice escalar global consolidado $V_j$ y análisis de varianza $\sigma^2$. |

### 6. Criterio de Decisión ante Empates: Análisis de Perfiles y Varianza
Si dos o más variantes obtienen puntuaciones ponderadas idénticas o muy cercanas ($V_A \approx V_B$), la selección se define analizando el perfil de dispersión de las calificaciones puntuales:

$$\mu_j = \frac{1}{M} \sum_{i=1}^{M} p_{ij}, \qquad \sigma_j^2 = \frac{1}{M} \sum_{i=1}^{M} (p_{ij} - \mu_j)^2, \qquad \sigma_j = \sqrt{\sigma_j^2}$$

- $\mu_j$: Calificación técnica promedio no ponderada del concepto $j$.
- $\sigma_j^2$: Varianza de las notas otorgadas a la variante $j$.
- $\sigma_j$: Desviación estándar de las calificaciones.

#### Regla de Mitigación de Riesgos
- **Descarte de perfiles asimétricos:** Se descarta el concepto con mayor varianza ($\sigma_A \gg \sigma_B$) si contiene calificaciones individuales críticas en el rango deficiente ($p_{ij} \le 2.0$). Un concepto con deficiencias graves en ergonomía, seguridad o confiabilidad de componentes puede provocar la falla total de la máquina, a pesar de tener notas sobresalientes ($9 - 10$) en otros criterios.
- **Selección de perfiles balanceados:** Se selecciona el concepto con varianza reducida ($\sigma^2 \to 0$), lo que asegura un desempeño equilibrado y minimiza la incertidumbre constructiva e industrial.

---

## Bloque 5: Casos Resueltos de Ingeniería

### Caso 1: Descomposición Funcional de Máquina Cosechadora Agrícola
- **Caja Negra (Nivel 0):**
  - *Entradas:* Suelo agrícola con tubérculos enterrados, tallos y piedras ($M$); Potencia mecánica de la toma de fuerza del tractor ($E_{\text{mec}}$); Mandos de activación del operario ($S$).
  - *Salidas:* Tubérculos limpios transportados a tolva ($M$); Residuos evacuados: piedras, tierra suelta, follaje triturado ($M$); Calor por fricción y vibraciones disipadas ($E$); Señal de tolva llena ($S$).
- **Estructura Atómica de Subfunciones (Cumplimiento del balance de flujos):**
  1. $F_1$: Excavar y elevar el perfil de tierra mediante rejas anguladas de penetración ($M, E$).
  2. $F_2$: Disgregar y tamizar terrones de suelo mediante faja transportadora vibratoria inclinada ($M, E$).
  3. $F_3$: Separar piedras y cuerpos densos por mesa gravimétrica o flotación neumática ($M, E$).
  4. $F_4$: Desprender follaje y ramas gruesas mediante pares de rodillos contrarrotativos desbrozadores ($M, E$).
  5. $F_5$: Descargar tierra y piedras de regreso al surco agrícola (**canal físico explícito de evacuación continua de desechos**, $M, E$).
  6. $F_6$: Clasificar tubérculos por calibre dimensional con cilindro rotatorio perforado ($M, E$).
  7. $F_7$: Transportar y almacenar el producto seleccionado en la tolva de descarga ($M, E, S$).

### Caso 2: Evaluación Numérica con Árbol Ponderado y Desempate Estadístico
Considere el siguiente árbol de objetivos para una máquina industrial:

```
Objetivo Global: Máquina Industrial Optimizada (100%)
├── O1: Eficiencia Económico-Operativa (p_1 = 50%)
│   ├── O1.1: Costos de Operación Directos (p_11 = 67% de O1)
│   │   ├── C_1: Consumo de combustible / energía (p_111 = 25% de O1.1)
│   │   └── C_2: Consumo de insumos y lubricantes (p_112 = 75% de O1.1)
│   └── O1.2: Costos de Mantenimiento (p_12 = 33% de O1)
│       └── C_3: Accesibilidad mecánica de servicio (p_121 = 100% de O1.2)
├── O2: Rendimiento Mecánico y Ligereza (p_2 = 25%)
│   └── C_4: Relación masa/potencia instalada (p_21 = 100% de O2)
└── O3: Seguridad Operativa y Ergonomía (p_3 = 25%)
    └── C_5: Ergonomía de mandos y nivel de ruido (p_31 = 100% de O3)
```

#### Paso 1: Cálculo analítico de pesos absolutos terminales ($g_i$)
- $g_1 = 0.50 \cdot 0.67 \cdot 0.25 = 0.08375 \approx 0.084 \quad (8.4\%)$
- $g_2 = 0.50 \cdot 0.67 \cdot 0.75 = 0.25125 \approx 0.251 \quad (25.1\%)$
- $g_3 = 0.50 \cdot 0.33 \cdot 1.00 = 0.16500 = 0.165 \quad (16.5\%)$
- $g_4 = 0.25 \cdot 1.00 = 0.25000 = 0.250 \quad (25.0\%)$
- $g_5 = 0.25 \cdot 1.00 = 0.25000 = 0.250 \quad (25.0\%)$
- *Comprobación:* $\sum g_i = 0.08375 + 0.25125 + 0.165 + 0.25 + 0.25 = 1.0000 \quad (100\%)$.

#### Paso 2: Evaluación de dos conceptos en competencia
- **Concepto A (Riesgoso / Asimétrico):** $p_A = [10.0, 2.0, 2.0, 10.0, 6.0]^T$
- **Concepto B (Balanceado / Robusto):** $p_B = [6.0, 6.0, 6.0, 6.0, 6.0]^T$

Suponga una distribución uniforme de pesos en los criterios para la fase de desempate ($g_i = 0.20$):

$$V_A = 0.20(10 + 2 + 2 + 10 + 6) = 0.20 \cdot 30 = 6.00$$

$$V_B = 0.20(6 + 6 + 6 + 6 + 6) = 0.20 \cdot 30 = 6.00$$

Ambos conceptos empatan con una calificación de $6.00 / 10.00$.

#### Paso 3: Análisis estadístico de desempate
- **Concepto A:**
  $$\mu_A = 6.00, \qquad \sigma_A^2 = \frac{(10-6)^2 + (2-6)^2 + (2-6)^2 + (10-6)^2 + (6-6)^2}{5} = \frac{16 + 16 + 16 + 16 + 0}{5} = 12.80$$
  $$\sigma_A = \sqrt{12.80} \approx 3.58$$
- **Concepto B:**
  $$\mu_B = 6.00, \qquad \sigma_B^2 = 0.00, \qquad \sigma_B = 0.00$$

*Decisión de ingeniería:* El Concepto A presenta calificaciones críticas inadmisibles ($p_{12} = 2.0$ y $p_{13} = 2.0$) que comprometen severamente el costo de mantenimiento y el consumo de lubricantes. Se descarta el Concepto A y **se selecciona el Concepto B** por su perfil de riesgo nulo y desempeño homogéneo.

---

## Bloque 6: Formulario Maestro Consolidado y Herramientas de Cómputo

### 1. Tabla de Ecuaciones y Modelos del Curso

| Ecuación | Variables, Definiciones y Unidades | Contexto de Aplicación |
| :--- | :--- | :--- |
| $$q = \frac{1}{2} \rho v^2$$ | $q$: Presión dinámica ($\text{Pa}$).<br>$\rho$: Densidad del fluido ($\text{kg/m}^3$).<br>$v$: Velocidad relativa de avance ($\text{m/s}$). | Cargas aerodinámicas de impacto, toberas de admisión y diseño bioinspirado. |
| $$\tau = \mu \frac{dv}{dy}$$ | $\tau$: Esfuerzo cortante ($\text{N/m}^2$).<br>$\mu$: Viscosidad dinámica ($\text{Pa}\cdot\text{s}$).<br>$\frac{dv}{dy}$: Gradiente de deformación angular ($\text{s}^{-1}$). | Dimensionamiento discursivo de transductores de par viscoso y amortiguadores de fluidos. |
| $$a = \frac{F}{m}$$ | $a$: Aceleración lineal ($\text{m/s}^2$).<br>$F$: Fuerza de inercia medida por transductor ($\text{N}$).<br>$m$: Masa sísmica constante calibrada ($\text{kg}$). | Medición inercial de aceleración sin ruido de doble diferenciación numérica. |
| $$N = \prod_{i=1}^n m_i$$ | $N$: Número total de arquitecturas posibles (adimensional).<br>$n$: Número de subfunciones elementales.<br>$m_i$: Cantidad de principios de solución para la subfunción $i$. | Cuantificación del espacio combinatorio en la Matriz Morfológica de Zwicky. |
| $$R_{sys} = \prod_{j=1}^k R_j$$ | $R_{sys}$: Confiabilidad global del sistema ($[0, 1]$).<br>$R_j$: Confiabilidad individual del componente $j$ ($[0, 1]$).<br>$k$: Número total de componentes funcionales en serie. | Evaluación del impacto de la complejidad mecánica y de control en la probabilidad de falla. |
| $$P_{\text{pase}} = \prod_{l=1}^6 C_l$$ | $P_{\text{pase}}$: Indicador booleano de viabilidad ($1$: pasa, $0$: descartado).<br>$C_l$: Cumplimiento de cada una de las 6 compuertas de Pahl & Beitz. | Filtro preliminar de conceptos sintetizados antes de la evaluación multicriterio. |
| $$g_i = \prod_{k=1}^L w_{i, k}$$ | $g_i$: Peso global del criterio terminal $i$ ($\sum g_i = 1$).<br>$w_{i, k}$: Peso relativo en el nivel jerárquico $k$.<br>$L$: Profundidad de ramas del árbol de objetivos. | Obtención determinista de pesos terminales en el árbol de objetivos de Pahl & Beitz. |
| $$V_j = \sum_{i=1}^M g_i p_{ij}$$ | $V_j$: Calificación técnica global del concepto $j$ ($[0, 10]$).<br>$g_i$: Ponderación global normalizada del criterio $i$.<br>$p_{ij}$: Puntaje técnico puntual asignado ($[0, 10]$). | Selección cuantitativa final del concepto óptimo de solución en la máquina. |
| $$x_j = \frac{\sum s_{t, kj}}{4 n_t}$$ | $x_j$: Coeficiente técnico normalizado VDI 2225 ($[0, 1.0]$).<br>$s_{t, kj}$: Puntuación técnica ($s \in \{0, 1, 2, 3, 4\}$).<br>$n_t$: Cantidad de criterios técnicos evaluados. | Proyección horizontal sobre el eje de valor técnico en la norma VDI 2225. |
| $$y_j = \frac{\sum s_{e, ej}}{4 n_e}$$ | $y_j$: Coeficiente económico normalizado VDI 2225 ($[0, 1.0]$).<br>$s_{e, ej}$: Puntuación de costo ($s \in \{0, 1, 2, 3, 4\}$).<br>$n_e$: Cantidad de criterios de costo evaluados. | Proyección vertical sobre el eje de valor económico en la norma VDI 2225. |
| $$\sigma_j^2 = \frac{1}{M}\sum (p_{ij} - \mu_j)^2$$ | $\sigma_j^2$: Varianza de los puntajes de la variante $j$.<br>$\mu_j$: Promedio no ponderado de las calificaciones.<br>$p_{ij}$: Calificación puntual del criterio $i$. | Análisis de dispersión y mitigación del riesgo técnico ante empates en $V_j$. |

---

### 2. Implementación Computacional en Python

El siguiente script calcula los pesos globales a partir del árbol de objetivos, evalúa los conceptos mediante suma ponderada y VDI 2225, y resuelve empates analizando la varianza y la presencia de notas críticas:

```python
import numpy as np

# 1. Definición del Árbol de Objetivos Jerárquico: ramas con pesos locales
arbol_pesos = {
    "Consumo_combustible": [0.50, 0.67, 0.25],
    "Consumo_lubricante":  [0.50, 0.67, 0.75],
    "Mantenibilidad":      [0.50, 0.33, 1.00],
    "Relacion_peso_pot":   [0.25, 1.00],
    "Ergonomia_ruido":     [0.25, 1.00]
}

# Cálculo de ponderaciones terminales absolutas (g_i)
g = {criterio: float(np.prod(pesos)) for criterio, pesos in arbol_pesos.items()}

print("=" * 60)
print("PONDERACIONES TERMINALES CALCULADAS (g_i)")
print("=" * 60)
for crit, peso in g.items():
    print(f"  - {crit:22s}: {peso * 100:6.3f} % (g_i = {peso:.5f})")

suma_pesos = sum(g.values())
print(f"\nSuma total de pesos (debe ser 1.000): {suma_pesos:.5f}\n")
assert np.isclose(suma_pesos, 1.00), "Error: La sumatoria de pesos no es unitaria."

# 2. Evaluación de Conceptos en Escala [0, 10]
criterios = list(g.keys())
vector_pesos = np.array([g[c] for c in criterios])

# Matriz de calificaciones: Concepto A (disperso) vs Concepto B (balanceado)
notas_A = np.array([10.0, 2.0, 2.0, 10.0, 6.0])
notas_B = np.array([6.0, 6.0, 6.0, 6.0, 6.0])

V_A = np.dot(vector_pesos, notas_A)
V_B = np.dot(vector_pesos, notas_B)

# 3. Análisis de Dispersión y Varianza
mu_A, var_A = np.mean(notas_A), np.var(notas_A)
mu_B, var_B = np.mean(notas_B), np.var(notas_B)

print("=" * 60)
print("EVALUACIÓN MULTICRITERIO Y ANÁLISIS DE RIESGO")
print("=" * 60)
print(f"Concepto A -> Valor Ponderado: {V_A:.3f} | Media: {mu_A:.2f} | Varianza: {var_A:.2f} | Sigma: {np.sqrt(var_A):.2f}")
print(f"Concepto B -> Valor Ponderado: {V_B:.3f} | Media: {mu_B:.2f} | Varianza: {var_B:.2f} | Sigma: {np.sqrt(var_B):.2f}")

# Criterio automatizado de decisión ante proximidad técnica
UMBRAL_EMPATE = 0.05
if abs(V_A - V_B) <= UMBRAL_EMPATE:
    print("\n[ALERTA]: Empate técnico detectado entre variantes.")
    tiene_criticos_A = np.any(notas_A <= 2.0)
    tiene_criticos_B = np.any(notas_B <= 2.0)
    
    if tiene_criticos_A and not tiene_criticos_B:
        print("DECISIÓN: Concepto A DESCARTADO por presentar notas críticas deficientes (p_ij <= 2.0).")
        print("CONCEPTO GANADOR: Concepto B (Diseño balanceado, robusto y de bajo riesgo operativo).")
    elif tiene_criticos_B and not tiene_criticos_A:
        print("CONCEPTO GANADOR: Concepto A.")
    else:
        ganador = "Concepto B" if var_B < var_A else "Concepto A"
        print(f"DECISIÓN: Seleccionado {ganador} por menor varianza de calificaciones.")

# 4. Evaluación VDI 2225 (Escala 0 a 4)
# Suponga notas técnicas discretas sobre 6 criterios y de costo sobre 2 criterios
s_tecnicos_A = np.array([4, 1, 1, 4, 2, 3])
s_costos_A   = np.array([3, 2])

x_A = np.sum(s_tecnicos_A) / (4.0 * len(s_tecnicos_A))
y_A = np.sum(s_costos_A)   / (4.0 * len(s_costos_A))

print("\n" + "=" * 60)
print(f"COORDENADAS VDI 2225 (CONCEPTO A): Valor Técnico x = {x_A:.3f} | Valor Económico y = {y_A:.3f}")
print("=" * 60)
```

---

### 3. Implementación Computacional en MATLAB / Octave

```matlab
%% COMPUTO DE CONFIABILIDAD SISTEMICA Y EVALUACION MULTICRITERIO
clear; clc;

% 1. Analisis de degradacion de confiabilidad por complejidad
R_componente = 0.90;
k_elementos = [2, 4, 6, 8, 10];
R_sistema = R_componente .^ k_elementos;

fprintf('============================================================\n');
fprintf('     CONFIABILIDAD SISTEMICA SEGUN NUMERO DE COMPONENTES    \n');
fprintf('============================================================\n');
for i = 1:length(k_elementos)
    fprintf('  Arquitectura con k = %2d elementos serie: R_sys = %6.2f %%\n', ...
            k_elementos(i), R_sistema(i) * 100);
end

% 2. Arbol jerarquico de pesos absolutos
p1 = 0.50; p11 = 0.67; p111 = 0.25; p112 = 0.75; p12 = 0.33; p121 = 1.00;
p2 = 0.25; p21 = 1.00;
p3 = 0.25; p31 = 1.00;

g = [p1*p11*p111; ... % Consumo combustible
     p1*p11*p112; ... % Consumo lubricante
     p1*p12*p121; ... % Mantenimiento
     p2*p21;      ... % Peso/Potencia
     p3*p31];         % Ergonomia/Ruido

fprintf('\nSumatoria total de pesos: %.5f\n', sum(g));

% 3. Evaluacion de Variantes de Diseno
notas_A = [10.0; 2.0; 2.0; 10.0; 6.0];
notas_B = [ 6.0; 6.0; 6.0;  6.0; 6.0];

V_A = g' * notas_A;
V_B = g' * notas_B;

sigma_A = std(notas_A, 1); % Normalizado por N
sigma_B = std(notas_B, 1);

fprintf('\n============================================================\n');
fprintf('               RESULTADOS DE LA EVALUACION                  \n');
fprintf('============================================================\n');
fprintf('Concepto A: Valor = %.3f | Sigma = %.2f\n', V_A, sigma_A);
fprintf('Concepto B: Valor = %.3f | Sigma = %.2f\n', V_B, sigma_B);

if any(notas_A <= 2.0)
    fprintf('\nADVERTENCIA: Concepto A contiene calificaciones criticas (p_ij <= 2.0).\n');
    fprintf('SELECCION FINAL: Se aprueba el Concepto B por estabilidad y confiabilidad.\n');
end

% 4. Evaluacion VDI 2225 (Valores adimensionales)
s_tec_A = [4, 1, 1, 4, 2, 3];
s_eco_A = [3, 2];

x_A = sum(s_tec_A) / (4 * length(s_tec_A));
y_A = sum(s_eco_A) / (4 * length(s_eco_A));

fprintf('\nCoordenada VDI 2225 Concepto A: (X = %.3f, Y = %.3f)\n', x_A, y_A);