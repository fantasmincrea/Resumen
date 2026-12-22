# Resumen Maestro y Formulario Completo: Ingeniería de Control 1 / Diseño Conceptual y Sistemático

---

## Bloque 1: Arquitectura Funcional, Balance de Flujos y Marco Sistemático

### 1. Qué es e intuición ("En sencillo")
El diseño en ingeniería mecatrónica y control aborda problemas mal condicionados (*ill-defined problems*), donde se conoce la necesidad global pero no la topología física interna de la máquina. La metodología de diseño sistemático (normas **VDI 2221**, **VDI 2225** y el marco de **Pahl & Beitz**) sustituye la improvisación por un proceso estructurado y determinista:
1. Se abstrae el problema convirtiendo la necesidad en una **Caja Negra (Nivel 0)** que procesa flujos fundamentales: **Materia ($M$)**, **Energía ($E$)** y **Señales ($S$)**.
2. Se descompone la caja negra en una red de **subfunciones atómicas** (operaciones unitarias elementales e irreducibles de transformación, transporte o almacenamiento).
3. Se asignan principios físicos de solución a cada subfunción para sintetizar arquitecturas completas sin caer en sesgos tecnológicos tempranos.

La secuencia formal del diseño conceptual sigue la trayectoria: Lista de Exigencias (Demandas y Deseos) $\to$ Caja Negra Global (Nivel 0) $\to$ Estructura Atómica de Funciones $\to$ Matriz Morfológica $\to$ Conceptos de Solución Integrales $\to$ Filtros de Viabilidad $\to$ Evaluación Multicriterio.

---

### 2. Clasificación de Exigencias: Demandas vs. Deseos
- **Demandas ($D$):** Requisitos de estricto cumplimiento, binarios y medibles (criterio pasa/no pasa). El incumplimiento de una sola demanda (por ejemplo: masa total $m \le 45\text{ kg}$, tensión de red de $220\text{ V AC}$ a $60\text{ Hz}$, o grado de protección hermética $\text{IP}65$) descalifica la alternativa sin importar sus ventajas en otros aspectos.
- **Deseos ($W$):** Metas de optimización que admiten gradación continua (por ejemplo: maximizar rendimiento energético, facilitar tareas de mantenimiento o reducir el nivel de ruido acústico). Se ponderan cuantitativamente en la evaluación multicriterio.

---

### 3. Modelo Canónico de Flujos y Principio de Conservación
Dentro del volumen de control del sistema mecatrónico rigen las leyes fundamentales de conservación:

$$\sum \dot{M}_{\text{in}} = \sum \dot{M}_{\text{out}}, \qquad \sum \dot{E}_{\text{in}} = \sum \dot{E}_{\text{out}} + \dot{E}_{\text{disipada}}$$

#### Tipología de Flujos
- **Flujo de Materia ($M$):** Materia prima entrante, producto transformado, subproductos y desechos continuos.
  - *Regla cardinal de evacuación de desechos:* Todo residuo material (viruta, polvo, tierra, ramas o fluidos residuales) requiere una subfunción física explícita de recolección y un canal continuo de descarga al exterior. Está prohibido modelar arquitecturas donde los residuos queden atrapados dentro del volumen de control.
- **Flujo de Energía ($E$):** Potencia eléctrica, mecánica (par torsional y velocidad angular), hidráulica, neumática o térmica. Toda energía introducida que no produzca trabajo útil debe balancearse como calor disipado o vibración mecánica.
- **Flujo de Señales ($S$):** Consignas operativas (botones, selectores, referencias de posición), variables físicas sensadas (presión, caudal, corriente, temperatura), buses de comunicación de campo y órdenes lógicas de control dirigidas a los actuadores.

---

### 4. Cuadro Comparativo de Niveles de Descomposición Funcional

| Nivel de Abstracción | Contenido y Alcance | Errores Frecuentes | Regla de Validación Formal |
| :--- | :--- | :--- | :--- |
| **Caja Negra (Nivel 0)** | Función global sintética del sistema; entradas y salidas totales de $E, M, S$. | Colocar marcas comerciales, modelos de componentes o tecnologías específicas (ej. "Motor trifásico WEG"). | No debe contener componentes físicos; solo verbos funcionales activos en infinitivo. |
| **Descomposición Macro** | Bloques funcionales agrupados por etapas termodinámicas o cinemáticas globales. | Agrupar múltiples transformaciones complejas en un solo bloque ambiguo (ej. "Cosechar y limpiar"). | Cada bloque debe marcar una frontera nítida de cambio de estado de los flujos principales. |
| **Estructura Atómica** | Subfunciones irreducibles de un único paso cinemático, térmico o eléctrico. | Subfunciones ciegas (sin flujo de salida) o generación de residuos sin canal de drenaje. | Cada subfunción procesa al menos un flujo ($E, M$ o $S$) de manera físicamente coherente y aislada. |

---

## Bloque 2: Métodos de Exploración Técnica e Ideación de Soluciones

### 1. Qué es e intuición ("En sencillo")
Para resolver cada subfunción elemental con un principio físico y geométrico determinado, no se apela a la inspiración aislada. Se recurre a cuatro vías estructuradas:
1. **Métodos convencionales:** Vigilancia tecnológica en literatura científica, normas internacionales, patentes industriales y catálogos de proveedores.
2. **Biomimética / Biónica:** Transferencia analógica de mecanismos biológicos optimizados por selección natural para minimizar consumo de energía o esfuerzos mecánicos.
3. **Métodos discursivos:** Deducción analítica y sistemática a partir de ecuaciones constitutivas y leyes físicas fundamentales.
4. **Métodos intuitivos estructurados:** Dinámicas grupales diseñadas para desinhibir la creatividad, eliminar sesgos de jerarquía y explorar espacios no convencionales.

---

### 2. Métodos Convencionales: Literatura, Catálogos y Patentes

#### Niveles de Madurez Tecnológica ($\text{TRL}$) y Fuentes
- **Artículos de investigación primaria ($\text{TRL} \le 4$):** Pruebas de concepto y validaciones en laboratorio. Presentan alto riesgo y no son recomendables para desarrollos que requieren despliegue industrial inmediato.
- **Revisiones del estado del arte (*Surveys/Reviews*):** Consolidados que comparan familias de tecnologías y permiten identificar tendencias consolidadas.
- **Manuales técnicos consolidados (Machinery's Handbook, Shigley, Pahl & Beitz):** Principios mecánicos validados analíticamente; describen soluciones probadas, aunque no reflejan restricciones comerciales recientes.
- **Catálogos de fabricantes y distribuidores industriales (ej. Festo, SKF, Siemens, RS, Digi-Key):** Reflejan la realidad del mercado y las normativas aplicables:
  - *Directiva RoHS:* Restricción de sustancias peligrosas en electrónica y electromecánica.
  - *Grados de protección IP/NEMA (IEC 60529):* Hermeticidad contra polvo y agua.
  - *Compatibilidad electromagnética (EMC) e interfaces industriales:* Buses de campo estandarizados (IO-Link, PROFINET, Modbus, CANopen).
- **Bases de patentes (Google Patents, Espacenet, WIPO):** Permiten acceder a soluciones mecánicas internas que los fabricantes suelen ocultar en carcasas herméticas.
  - *Regla de oro de búsqueda de patentes:* Las consultas deben formularse mediante **descriptores funcionales objetivos** (ej. "mecanismo volumétrico de dosificación de desplazamiento positivo"), nunca mediante nombres de marcas o denominaciones comerciales de fantasía.

---

### 3. Biónica y Transferencia Analógica

#### Mitigación de Gradientes de Presión Dinámica (Halcón Peregrino $\to$ Conos de Tobera)
El halcón peregrino (*Falco peregrinus*) alcanza picadas de más de $300\text{ km/h}$ regulando la presión de impacto mediante tubérculos cónicos en sus fosas nasales:

$$q = \frac{1}{2} \rho v^2$$

- $q$: Presión dinámica del fluido ($\text{Pa} = \text{N/m}^2$).
- $\rho$: Densidad del medio fluido ($\text{kg/m}^3$).
- $v$: Velocidad relativa respecto al fluido ($\text{m/s}$).

*Aplicación en ingeniería:* Diseño de conos de choque y tomas de admisión en motores a reacción para prevenir el desprendimiento turbulento del flujo a altas velocidades.

#### Retardo del Desprendimiento de Capa Límite (Ballena Jorobada $\to$ Palas Eólicas)
Los tubérculos cóncavos en el borde de ataque de las aletas pectorales de la ballena jorobada (*Megaptera novaeangliae*) generan vórtices contrarrotativos que reenergizan la capa límite, retrasando la pérdida de sustentación (*stall*) a ángulos de ataque pronunciados. Se traduce en palas eólicas con mayor par de arranque a velocidades reducidas de viento.

#### Adaptación de Impedancia de Choque (Martín Pescador $\to$ Proa del Tren Bala)
La geometría de cuña cónica suave del pico del martín pescador (*Alcedo atthis*) permite su entrada del aire al agua sin provocar ondas bruscas de compresión. Su transferencia a la proa del tren de alta velocidad Shinkansen Serie 500 disipó los frentes de onda y eliminó el estampido sónico (*tunnel boom*) al ingresar a túneles a más de $300\text{ km/h}$.

#### Mapeo por Analogía Funcional
Cuando se proyecta una máquina para un producto sin antecedentes directos en el mercado local, se extrapola la cinemática de procesos industriales análogos con materiales de textura, reología o geometría semejante (ej. diseñar una desenterradora de tubérculos nativos basándose en cosechadoras de maní; dosificar una masa viscosa a partir de máquinas formadoras de sachets de salsas densas).

---

### 4. Métodos Discursivos: Deducción Analítica desde Principios Físicos
Consiste en descomponer la variable de interés mediante sus ecuaciones constitutivas, formulando métodos de medición o actuación indirectos pero robustos.

#### Medición Inercial de Aceleración vs. Doble Derivación Numérica
- *Definición cinemática directa:*
  $$a(t) = \frac{d^2 x(t)}{dt^2}$$
  Si la posición contiene ruido estocástico de alta frecuencia $x(t) = x_0 \sin(\omega t) + \epsilon \sin(\omega_n t)$, la segunda derivada temporal resulta $\ddot{x}(t) = -\omega^2 x_0 \sin(\omega t) - \omega_n^2 \epsilon \sin(\omega_n t)$. Al ser $\omega_n \gg 1$, la diferenciación amplifica el ruido por un factor $\omega_n^2$, corrompiendo la señal de control.
- *Deducción discursiva por dinámica inercial:*
  $$\sum F = m \cdot a \implies a = \frac{F}{m}$$
  - $F$: Fuerza de inercia transmitida por una masa sísmica confinada ($\text{N}$).
  - $m$: Masa de prueba constante y calibrada ($\text{kg}$).
  - $a$: Aceleración lineal del sistema ($\text{m/s}^2$).

Instrumentando la masa sísmica sobre un cristal piezoeléctrico o galga extensométrica ($F = k \cdot \Delta x$), la aceleración se obtiene mediante una lectura directa de fuerza, eliminando el ruido de diferenciación numérica.

#### Medición Indirecta de Viscosidad Dinámica
A partir de la Ley de Newton de los fluidos viscosos:

$$\tau = \mu \frac{dv}{dy} \implies \mu = \frac{\tau}{\frac{dv}{dy}} = \frac{\frac{T}{2\pi R^2 L}}{\frac{\omega R}{h}}$$

- $\tau$: Esfuerzo cortante tangencial ($\text{Pa} = \text{N/m}^2$).
- $\mu$: Viscosidad dinámica del fluido ($\text{Pa}\cdot\text{s}$).
- $\frac{dv}{dy}$: Gradiente transversal de velocidad ($\text{s}^{-1}$).
- $T$: Par torsional resistente medido en el eje motriz ($\text{N}\cdot\text{m}$).
- $\omega$: Velocidad angular impuesta al cilindro rotor ($\text{rad/s}$).
- $R, L, h$: Radio del cilindro, longitud de inmersión y holgura anular entre cilindros concéntricos ($\text{m}$).

El sensor no "mide" viscosidad directamente: impone un gradiente cinemático controlado ($\omega R / h$) y lee el par reactivo en el eje ($T$), obteniendo $\mu$ analíticamente.

---

### 5. Métodos Intuitivos Estructurados

| Método | Participantes y Dinámica | Reglas Cardinales | Aplicación Recomendada |
| :--- | :--- | :--- | :--- |
| **Brainstorming** | $5$ a $15$ personas; sesión de $30 - 45\text{ min}$. | Prohibición estricta de críticas o juicios en la fase de emisión; libre asociación; enfoque interdisciplinario. | Generación divergente inicial de ideas sin barreras tecnológicas previas. |
| **Método 6-3-5** | $6$ integrantes; $3$ ideas por hoja; $5$ rondas de rotación ($5\text{ min}$ cada una). | Silencio riguroso; cada participante enriquece, madura o recombina las $3$ ideas previas de la hoja recibida. | Genera $108$ propuestas en $30\text{ min}$; neutraliza a líderes dominantes en el equipo. |
| **Método de la Galería** | Bosquejo individual ($15\text{ min}$) seguido de exhibición simultánea en panel común. | Dibujos conceptuales claros visibles a distancia; discusión grupal abierta; segunda ronda de rediseño. | Síntesis de arreglos mecánicos, bastidores, cinemáticas y transmisiones. |
| **Método Delphi** | Panel de expertos externos anónimos; rondas consecutivas de consulta. | Un moderador compila y reenvía resúmenes estadísticos entre rondas sin revelar autorías. | Validación de viabilidad en tecnologías emergentes y estimación de riesgos técnicos. |
| **Sinéctica (Gordon)** | Grupo multidisciplinario conducido por un facilitador. | Obligación de usar analogías de campos no técnicos o no mecánicos; "hacer de lo extraño algo familiar". | Desbloqueo conceptual frente a problemas técnicos sin solución por vías convencionales. |

---

## Bloque 3: Síntesis de Conceptos, Matriz Morfológica y Cinemática Acoplada

### 1. Qué es e intuición ("En sencillo")
La **Matriz Morfológica (Zwicky)** organiza en sus filas las subfunciones elementales obtenidas del análisis funcional, y en sus columnas las alternativas técnicas viables identificadas para resolver cada subfunción. Un **Concepto de Solución** consiste en trazar una trayectoria coherente que seleccione exactamente un principio de solución física por cada fila.

En el diseño mecánico riguroso, cada celda de la matriz debe contener un **boceto esquemático que revele la cinemática interna** (trenes de engranajes, levas, cilindros neumáticos, mecanismos articulados). Queda prohibido el uso de bloques ciegos o cajas negras dentro de la matriz.

---

### 2. Espacio Combinatorio y Confiabilidad Sistémica
Si un sistema se descompone en $m$ subfunciones elementales, y para la subfunción $i$ existen $n_i$ principios de solución, el número total de máquinas posibles en el espacio combinatorio formal $N_t$ es:

$$N_t = \prod_{i=1}^{m} n_i = n_1 \cdot n_2 \cdot \dots \cdot n_m$$

Para un sistema con $m = 8$ subfunciones y $n_i = 4$ opciones tecnológicas por fila:

$$N_t = 4^8 = 65\,536\text{ combinaciones teóricas de máquinas}$$

#### Confiabilidad de Sistemas en Serie Funcional
Sea un sistema compuesto por $k$ componentes críticos conectados en serie operativa (la falla de cualquiera detiene el funcionamiento total de la máquina):

$$R_{sys} = \prod_{j=1}^{k} R_j$$

Bajo la suposición de componentes con fiabilidad nominal idéntica $R_j = R_{\text{nom}}$:

$$R_{sys} = (R_{\text{nom}})^k$$

- $R_{sys}$: Confiabilidad global del sistema durante el tiempo de misión ($0 \le R_{sys} \le 1.0$, adimensional).
- $R_j$: Confiabilidad individual del componente $j$ ($0 \le R_j \le 1.0$, adimensional).
- $k$: Cantidad total de componentes críticos en serie funcional.

#### Análisis Cuantitativo de Degradación por Complejidad
Asumiendo componentes industriales con fiabilidad unitaria de $R_{\text{nom}} = 0.90$ ($90\%$ de probabilidad de completar el ciclo de servicio sin fallas):
- Sistema mecánico cinemático integrado ($k = 3$ componentes en serie):
  $$R_{sys} = 0.90^3 = 0.7290 \implies 72.90\%$$
- Sistema sobrediseñado con control activo, servomotores y encoders ($k = 10$ componentes en serie):
  $$R_{sys} = 0.90^{10} \approx 0.3487 \implies 34.87\%$$

*Conclusión técnica:* Añadir lazos de control cerrados, actuadores adicionales y cableado innecesario degrada la fiabilidad operativa a menos de la mitad y multiplica los puntos potenciales de falla.

---

### 3. Matriz de Combinaciones Cinemáticas Relativas vs. Control Activo
Antes de incorporar manipuladores robóticos multieje o mesas cartesianas CNC servoaccionadas para trazar contornos planos, se debe evaluar el acoplamiento cinemático pasivo de movimientos relativos entre la bancada portapiezas y la herramienta:

$$\mathbf{M}_{\text{relativo}} = \mathbf{T}_{\text{pieza}} \times \mathbf{T}_{\text{herramienta}}$$

- **Movimientos de la pieza/mesa ($S$):** Estacionario ($S_1$), Traslación lineal ($S_2$), Oscilación armónica ($S_3$), Rotación continua ($S_4$), Rotación + Traslación ($S_5$).
- **Movimientos de la herramienta/cabezal ($A$):** Estacionario ($A_1$), Traslación ($A_2$), Oscilación ($A_3$), Rotación ($A_4$), Rotación + Traslación ($A_5$), Rotación + Oscilación ($A_6$).

Si la combinación pasiva de dos movimientos desacoplados (ejemplo: rotación continua en la base y oscilación lineal armónica en el cabezal, $S_4 \times A_3$) reproduce la trayectoria requerida, **la opción con control activo mediante servomotores queda descartada**.

| Criterio de Selección | Solución con Control Activo Multieje (CNC / Servomotores) | Solución Cinemática Pasiva Acoplada ($S_4 \times A_3$) |
| :--- | :--- | :--- |
| **Actuación** | Múltiples servomotores dedicados por eje. | Un solo motor eléctrico asíncrono a velocidad constante. |
| **Arquitectura de Control** | Drivers digitales, microcontrolador/PLC, encoders y lazos PID. | Tren de engranajes mecánicos, levas o bielas acopladas. |
| **Confiabilidad ($R_{sys}$)** | Baja (elevado número de componentes electrónicos y sensores en serie). | Muy alta (bajo recuento de piezas mecánicas robustas). |
| **Costo de Inversión** | Elevado en hardware electrónico, fuentes y cableado blindado. | Reducido a la manufactura y maquinado en taller mecánico. |
| **Mantenibilidad** | Requiere instrumental electrónico y software especializado. | Servicio convencional de rodamientos y lubricación básica. |

---

## Bloque 4: Filtros de Viabilidad y Evaluación Multicriterio

### 1. Qué es e intuición ("En sencillo")
De las miles o millones de combinaciones morfológicas, el equipo sintetiza cuatro conceptos representativos que superan un **Filtro Preliminar Booleano (Pahl & Beitz)**. Luego, las variantes viables se someten a evaluación formal mediante dos métodos complementarios:
- **Norma VDI 2225:** Evalúa criterios de forma horizontal, sin factores de ponderación subjetivos, proyectando la solución en un plano bidimensional de Valor Técnico ($X$) frente a Valor Económico ($Y$) en escala discreta de $0$ a $4$.
- **Método de Suma Ponderada Jerárquica (Costo-Beneficio):** Estructura los requisitos en un árbol de objetivos ramificado. Las hojas terminales reciben pesos absolutos cuya sumatoria totaliza $1.00$ ($100\%$) y se califican de $0$ a $10$. Los empates se dirimen mediante análisis de varianza para mitigar riesgos ocultos.

---

### 2. Filtro Preliminar Booleano de Viabilidad (Pahl & Beitz)
Para que un concepto sea evaluado, debe superar sin excepción las seis compuertas lógicas:

$$P_{\text{pase}} = \prod_{l=1}^{6} C_l = 1 \qquad (C_l \in \{0, 1\})$$

1. **$C_1$ - Compatibilidad Física y Cinemática:** Los principios de solución elegidos se acoplan geométricamente y comparten interfaces energéticas coherentes.
2. **$C_2$ - Cumplimiento de Demandas ($D$):** Respeta todas las restricciones obligatorias de la lista de exigencias.
3. **$C_3$ - Realizabilidad de Manufactura:** Existen procesos de taller y materiales comerciales accesibles para fabricarlo en el plazo estipulado.
4. **$C_4$ - Costo Admisible Preliminar:** El presupuesto estimado de piezas comerciales y mecanizado se mantiene dentro del margen de inversión asignado.
5. **$C_5$ - Seguridad Operativa y Normativa:** Cumple directivas de seguridad humana, ergonomía y contención ambiental.
6. **$C_6$ - Competencia Técnica del Equipo:** El equipo de ingeniería cuenta con los fundamentos teóricos para modelar, simular y controlar la máquina.

---

### 3. Formulación del Método de Suma Ponderada Jerárquica

#### Deducción del Peso Absoluto Terminal ($w_j$ o $g_i$)
A partir de un árbol jerárquico de objetivos con $L$ niveles de ramificación:

$$w_j = \prod_{k \in \text{rama}(j)} w_{k,\text{rel}}, \qquad \sum_{j=1}^{M} w_j = 1.00 \quad (100\%)$$

- $w_j$: Peso global normalizado del criterio de la hoja terminal $j$ ($0 \le w_j \le 1.0$, adimensional).
- $w_{k,\text{rel}}$: Peso local asignado en el nivel jerárquico $k$ a lo largo de la rama del criterio $j$ ($\sum w_{k,\text{rel}} = 1.00$ en cada bifurcación).
- $M$: Número total de criterios terminales (hojas del árbol).

#### Índice de Mérito Ponderado Global ($\Phi_V$ o $V_j$)

$$\Phi_V = \sum_{j=1}^{M} w_j \cdot p_{j,V}$$

- $\Phi_V$: Calificación técnica global de la variante evaluada ($0 \le \Phi_V \le 10$, adimensional).
- $p_{j,V}$: Calificación técnica puntual asignada a la variante $V$ en el criterio terminal $j$ ($0 \le p_{j,V} \le 10$).

*Regla de aplicación:* La calificación $p_{j,V}$ se asigna a la **arquitectura integral de la máquina completa**, jamás a componentes aislados o subfunciones desconectadas.

---

### 4. Formulación de la Norma VDI 2225
La norma VDI 2225 evita sesgos de ponderación en fases tempranas. Trata todos los criterios con peso unitario uniforme y desacopla el eje técnico del eje económico:

$$X_j = \frac{\sum_{k=1}^{n_t} s_{t, kj}}{s_{\text{max}} \cdot n_t} = \frac{\sum_{k=1}^{n_t} s_{t, kj}}{4 \cdot n_t}, \qquad Y_j = \frac{\sum_{e=1}^{n_e} s_{e, ej}}{s_{\text{max}} \cdot n_e} = \frac{\sum_{e=1}^{n_e} s_{e, ej}}{4 \cdot n_e}$$

- $X_j$: Coeficiente de valor técnico normalizado de la variante $j$ ($0 \le X_j \le 1.0$, adimensional).
- $Y_j$: Coeficiente de valor económico normalizado de la variante $j$ ($0 \le Y_j \le 1.0$, adimensional).
- $s_{t, kj}, s_{e, ej}$: Calificaciones puntuales en la escala entera $\{0, 1, 2, 3, 4\}$.
- $n_t, n_e$: Cantidad total de criterios técnicos y económicos evaluados.
- $s_{\text{max}} = 4$: Puntuación máxima por criterio.

**Escala de Evaluación VDI 2225:**
- $0$: Insatisfactorio / Deficiente (inadmisible técnica o económicamente).
- $1$: Apenas aceptable (solución precaria o con riesgos operativos).
- $2$: Aceptable / Suficiente (satisface las exigencias estándar de la industria).
- $3$: Bueno (presenta ventajas técnicas o comerciales claras).
- $4$: Ideal / Excelente (límite del estado del arte teórico y comercial).

---

### 5. Cuadro Comparativo entre Metodologías de Selección Multicriterio

| Atributo / Parámetro | Método VDI 2225 (Norma Alemana) | Método Suma Ponderada (Pahl & Beitz) | Matriz de Pugh (Selección por Concepto Base) |
| :--- | :--- | :--- | :--- |
| **Estructura de Criterios** | Horizontal; peso uniforme para todos los criterios. | Árbol jerárquico ramificado multinivel. | Lista plana contrastada frente a una línea de base (*Datum*). |
| **Ponderación** | No pondera ($w_i = 1/n$). | Ponderación estricta y recursiva ($\sum w_j = 1.00$). | Generalmente no ponderada; compara cualitativamente. |
| **Escala de Notas** | Discreta y cerrada de $0$ a $4$ puntos. | Semicontinua o entera de $0$ a $10$ puntos. | Escala ternaria relativa: $\{+, -, S\}$ ($+1, -1, 0$). |
| **Tratamiento Económico** | Desacoplado en plano $X$ (técnico) vs. $Y$ (económico). | Integrado en rama ponderada o como ratio $V/C$. | Incluido como un criterio más frente al *Datum*. |
| **Visualización** | Diagrama de dispersión 2D hacia la meta ideal $(1.0, 1.0)$. | Índice escalar único $\Phi_V$ y perfil de varianza $\sigma^2$. | Conteo neto de ventajas frente a la referencia $(\sum + - \sum -)$. |
| **Etapa Recomendada** | Filtrado preliminar de conceptos a nivel de ingeniería básica. | Justificación cuantitativa final del concepto definitivo. | Descarte rápido de ideas en etapas iniciales de lluvia de ideas. |

---

### 6. Criterio de Decisión ante Empates: Análisis de Perfil y Varianza
Cuando dos o más variantes obtienen índices globales virtualmente indistinguibles ($\Phi_A \approx \Phi_B$), se dirime la elección evaluando la distribución interna de las notas puntuales:

$$\mu_j = \frac{1}{M} \sum_{i=1}^{M} p_{ij}, \qquad \sigma_j^2 = \frac{1}{M} \sum_{i=1}^{M} (p_{ij} - \mu_j)^2, \qquad \sigma_j = \sqrt{\sigma_j^2}$$

- $\mu_j$: Promedio aritmético no ponderado de las calificaciones de la variante $j$.
- $\sigma_j^2$: Varianza de las notas puntuales asignadas.
- $\sigma_j$: Desviación estándar del vector de notas.

#### Protocolo de Decisión Técnica
1. **Detección de notas críticas:** Se descarta de inmediato cualquier concepto que presente calificaciones individuales deficientes ($p_{ij} \le 2.0$), incluso si posee puntuaciones sobresalientes ($9 - 10$) en otros rubros. Una falla crítica en seguridad, rigidez estructural o mantenibilidad invalida la operación de la máquina.
2. **Minimización de varianza:** Entre variantes sin notas críticas, **se selecciona la de menor varianza ($\sigma^2 \to 0$)**, pues garantiza un desempeño homogéneo, predecible y de mínimo riesgo de manufactura.

---

## Bloque 5: Casos Resueltos de Ingeniería

### Caso 1: Descomposición Funcional de una Cosechadora Agrícola
- **Caja Negra (Nivel 0):**
  - *Entradas:* Franja de suelo con tubérculos enterrados, terrones y maleza ($M$); Potencia mecánica transmitida por la toma de fuerza del tractor ($E$); Consignas de altura de corte del operador ($S$).
  - *Salidas:* Tubérculos limpios transportados a tolva de almacenamiento ($M$); Residuos evacuados: piedras, tierra suelta y follaje triturado ($M$); Calor por fricción y vibraciones disipadas ($E$); Señal de tolva llena hacia cabina ($S$).
- **Estructura Atómica de Subfunciones (Cumplimiento de conservación):**
  1. $F_1$: Penetrar y elevar el perfil de tierra mediante rejas anguladas ($M, E$).
  2. $F_2$: Disgregar terrones de suelo mediante criba vibratoria inclinada ($M, E$).
  3. $F_3$: Separar piedras y cuerpos densos mediante mesa gravimétrica o flotación neumática ($M, E$).
  4. $F_4$: Desprender follaje y ramas gruesas mediante rodillos contrarrotativos desbrozadores ($M, E$).
  5. $F_5$: Descargar tierra y piedras de regreso al terreno (**canal físico obligatorio de evacuación continua de desechos**, $M, E$).
  6. $F_6$: Calibrar tubérculos por tamaño mediante tambor rotatorio perforado ($M, E$).
  7. $F_7$: Transportar el producto seleccionado al depósito de almacenamiento ($M, E, S$).

---

### Caso 2: Evaluación Numérica con Árbol Ponderado y Desempate Estadístico
Considere el siguiente árbol de objetivos para una máquina clasificadora agroindustrial:
- **Nivel 0:** Máquina Optimizada ($100\%$).
- **Nivel 1:**
  - $O_1$: Costos Operativos y Mantenimiento ($w_{O1} = 0.50$).
  - $O_2$: Rendimiento Mecánico y Capacidad ($w_{O2} = 0.25$).
  - $O_3$: Seguridad y Ergonomía ($w_{O3} = 0.25$).
- **Nivel 2 (para $O_1$):**
  - $O_{1.1}$: Consumos Directos ($w_{O1.1} = 0.67$ de $O_1$).
  - $O_{1.2}$: Servicio Mecánico ($w_{O1.2} = 0.33$ de $O_1$).
- **Nivel 3 (Hojas terminales):**
  - $C_1$: Consumo de energía eléctrica ($w_{C1} = 0.25$ de $O_{1.1}$).
  - $C_2$: Consumo de lubricantes y piezas de desgaste ($w_{C2} = 0.75$ de $O_{1.1}$).
  - $C_3$: Accesibilidad de mantenimiento preventivo ($w_{C3} = 1.00$ de $O_{1.2}$).
  - $C_4$: Capacidad de procesamiento volumétrico ($w_{C4} = 1.00$ de $O_2$).
  - $C_5$: Ergonomía de mandos y atenuación de ruido ($w_{C5} = 1.00$ de $O_3$).

#### Paso 1: Deducción analítica de pesos absolutos terminales ($w_j$)
- $w_1 = 0.50 \cdot 0.67 \cdot 0.25 = 0.08375 \quad (8.375\%)$
- $w_2 = 0.50 \cdot 0.67 \cdot 0.75 = 0.25125 \quad (25.125\%)$
- $w_3 = 0.50 \cdot 0.33 \cdot 1.00 = 0.16500 \quad (16.500\%)$
- $w_4 = 0.25 \cdot 1.00 = 0.25000 \quad (25.000\%)$
- $w_5 = 0.25 \cdot 1.00 = 0.25000 \quad (25.000\%)$
- *Comprobación de consistencia:* $\sum_{j=1}^5 w_j = 0.08375 + 0.25125 + 0.16500 + 0.25000 + 0.25000 = 1.00000 \quad (100\%)$.

#### Paso 2: Evaluación comparativa de variantes en competencia
Se confrontan dos conceptos que superaron el filtro preliminar:
- **Concepto A (Asimétrico y de alto riesgo):** $p_A = [10.0, 2.0, 2.0, 10.0, 6.0]^T$
- **Concepto B (Balanceado y robusto):** $p_B = [6.0, 6.0, 6.0, 6.0, 6.0]^T$

Asumiendo una ponderación balanceada para contrastar el efecto de dispersión ($w_j = 0.20$ para todo $j$):

$$\Phi_A = 0.20 \cdot (10.0 + 2.0 + 2.0 + 10.0 + 6.0) = 0.20 \cdot 30.0 = 6.00$$

$$\Phi_B = 0.20 \cdot (6.0 + 6.0 + 6.0 + 6.0 + 6.0) = 0.20 \cdot 30.0 = 6.00$$

Ambos conceptos empatan numéricamente con una nota ponderada de $\Phi = 6.00 / 10.00$.

#### Paso 3: Análisis estadístico de desempate
- **Concepto A:**
  $$\mu_A = 6.00, \qquad \sigma_A^2 = \frac{(10-6)^2 + (2-6)^2 + (2-6)^2 + (10-6)^2 + (6-6)^2}{5} = \frac{16 + 16 + 16 + 16 + 0}{5} = 12.80$$
  $$\sigma_A = \sqrt{12.80} \approx 3.58$$
- **Concepto B:**
  $$\mu_B = 6.00, \qquad \sigma_B^2 = 0.00, \qquad \sigma_B = 0.00$$

*Decisión de ingeniería:* El Concepto A presenta calificaciones deficientes inadmisibles ($p_2 = 2.0$ y $p_3 = 2.0$) que comprometen el desgaste mecánico y la accesibilidad técnica. Se descarta el Concepto A y **se selecciona formalmente el Concepto B** por presentar varianza nula ($\sigma_B = 0.00$) y bajo riesgo de puesta en marcha.

---

## Bloque 6: Formulario Maestro Consolidado y Códigos de Cómputo

### 1. Formulario Maestro Unificado

| Ecuación y Modelo | Variables, Notación y Unidades | Contexto de Aplicación |
| :--- | :--- | :--- |
| $$q = \frac{1}{2} \rho v^2$$ | $q$: Presión dinámica ($\text{Pa} = \text{N/m}^2$).<br>$\rho$: Densidad del fluido ($\text{kg/m}^3$).<br>$v$: Velocidad de avance respecto al fluido ($\text{m/s}$). | Fuerzas de choque aerodinámico, toberas y perfiles biónicos. |
| $$\tau = \mu \frac{dv}{dy}$$ | $\tau$: Esfuerzo cortante ($\text{Pa} = \text{N/m}^2$).<br>$\mu$: Viscosidad dinámica ($\text{Pa}\cdot\text{s}$).<br>$\frac{dv}{dy}$: Gradiente transversal de velocidad ($\text{s}^{-1}$). | Dimensionamiento discursivo de viscosímetros y frenos viscosos. |
| $$a = \frac{F}{m}$$ | $a$: Aceleración lineal ($\text{m/s}^2$).<br>$F$: Fuerza inercial medida por transductor ($\text{N}$).<br>$m$: Masa sísmica confinada ($\text{kg}$). | Medición inercial limpia sin derivación numérica de posición. |
| $$N_t = \prod_{i=1}^m n_i$$ | $N_t$: Número total de arquitecturas teóricas (adimensional).<br>$m$: Número de subfunciones elementales.<br>$n_i$: Principios de solución para la subfunción $i$. | Cuantificación del espacio de diseño en la Matriz Morfológica. |
| $$R_{sys} = \prod_{j=1}^k R_j = (R_{\text{nom}})^k$$ | $R_{sys}$: Confiabilidad global del sistema ($[0, 1]$).<br>$R_j, R_{\text{nom}}$: Confiabilidad individual de cada componente.<br>$k$: Cantidad total de componentes críticos en serie. | Penalización de supervivencia por exceso de componentes en serie. |
| $$P_{\text{pase}} = \prod_{l=1}^6 C_l$$ | $P_{\text{pase}}$: Indicador booleano de viabilidad ($1$: pasa, $0$: descarta).<br>$C_l$: Cumplimiento de cada compuerta de Pahl & Beitz. | Filtro preliminar de conceptos antes de la evaluación formal. |
| $$w_j = \prod_{k \in \text{rama}} w_{k,\text{rel}}$$ | $w_j$: Peso global normalizado de la hoja terminal $j$ ($\sum w_j = 1$).<br>$w_{k,\text{rel}}$: Peso local en cada nodo de la rama. | Obtención determinista de pesos en árbol de objetivos jerárquico. |
| $$\Phi_V = \sum_{j=1}^M w_j \cdot p_{j,V}$$ | $\Phi_V$: Índice de mérito técnico global del concepto ($[0, 10]$).<br>$w_j$: Ponderación global de la hoja $j$.<br>$p_{j,V}$: Calificación técnica puntual del concepto completo ($[0, 10]$). | Selección cuantitativa final por el método de Costo-Beneficio. |
| $$X_j = \frac{\sum s_{t, kj}}{4 n_t}, \quad Y_j = \frac{\sum s_{e, ej}}{4 n_e}$$ | $X_j$: Coeficiente técnico normalizado VDI 2225 ($[0, 1.0]$).<br>$Y_j$: Coeficiente económico normalizado VDI 2225 ($[0, 1.0]$).<br>$s_t, s_e$: Puntuaciones discretas ($\{0, 1, 2, 3, 4\}$).<br>$n_t, n_e$: Número de criterios técnicos y de costos. | Proyección desacoplada sobre el plano técnico-económico VDI 2225. |
| $$\sigma^2 = \frac{1}{M}\sum_{i=1}^M (p_i - \mu)^2$$ | $\sigma^2$: Varianza de las notas otorgadas a la variante.<br>$\mu$: Promedio aritmético no ponderado de las notas.<br>$p_i$: Calificación puntual del criterio terminal $i$. | Análisis de riesgo técnico y criterio de desempate objetivo. |

---

### 2. Implementación Computacional en Python

```python
import numpy as np

# 1. Definicion recursiva del arbol jerarquico de objetivos
arbol_objetivos = {
    "Consumo_energia":     [0.50, 0.67, 0.25],
    "Consumo_lubricante":  [0.50, 0.67, 0.75],
    "Mantenibilidad":      [0.50, 0.33, 1.00],
    "Capacidad_vol":       [0.25, 1.00],
    "Seguridad_ergonomia": [0.25, 1.00]
}

# Calculo formal de pesos globales terminales (w_j)
w = {criterio: float(np.prod(pesos_rama)) for criterio, pesos_rama in arbol_objetivos.items()}

print("=" * 65)
print("PONDERACIONES TERMINALES CALCULADAS EN EL ARBOL (w_j)")
print("=" * 65)
for crit, valor_w in w.items():
    print(f"  - {crit:20s}: {valor_w * 100:6.3f} % (w_j = {valor_w:.5f})")

suma_pesos = sum(w.values())
print(f"\nSumatoria total de pesos: {suma_pesos:.5f}")
assert np.isclose(suma_pesos, 1.00), "Error analitico: la sumatoria de pesos debe ser 1.000."

# 2. Evaluacion de Variantes por Suma Ponderada (Escala 0 a 10)
criterios = list(w.keys())
vector_w = np.array([w[c] for c in criterios])

# Notas asignadas al concepto completo: A (asimetrico) vs B (balanceado)
notas_A = np.array([10.0, 2.0, 2.0, 10.0, 6.0])
notas_B = np.array([6.0, 6.0, 6.0, 6.0, 6.0])

Phi_A = float(np.dot(vector_w, notas_A))
Phi_B = float(np.dot(vector_w, notas_B))

# 3. Analisis Estadistico de Riesgo (Varianza y Desviacion)
mu_A, var_A = float(np.mean(notas_A)), float(np.var(notas_A))
mu_B, var_B = float(np.mean(notas_B)), float(np.var(notas_B))

print("\n" + "=" * 65)
print("EVALUACION MULTICRITERIO Y ANALISIS DE RIESGO TECNICO")
print("=" * 65)
print(f"Concepto A -> Indice Global: {Phi_A:.3f} | Media: {mu_A:.2f} | Varianza: {var_A:.2f} | Sigma: {np.sqrt(var_A):.2f}")
print(f"Concepto B -> Indice Global: {Phi_B:.3f} | Media: {mu_B:.2f} | Varianza: {var_B:.2f} | Sigma: {np.sqrt(var_B):.2f}")

# Algoritmo de desempate determinista
TOLERANCIA_EMPATE = 0.05
if abs(Phi_A - Phi_B) <= TOLERANCIA_EMPATE:
    print("\n[ALERTA]: Empate tecnico detectado entre variantes.")
    tiene_criticos_A = bool(np.any(notas_A <= 2.0))
    tiene_criticos_B = bool(np.any(notas_B <= 2.0))
    
    if tiene_criticos_A and not tiene_criticos_B:
        print("DECISION: Concepto A DESCARTADO por notas criticas deficientes (p_j <= 2.0).")
        print("CONCEPTO SELECCIONADO: Concepto B (Diseno balanceado y de minimo riesgo).")
    elif tiene_criticos_B and not tiene_criticos_A:
        print("CONCEPTO SELECCIONADO: Concepto A.")
    else:
        ganador = "Concepto B" if var_B < var_A else "Concepto A"
        print(f"DECISION: Variante {ganador} elegida por menor varianza de diseno.")

# 4. Evaluacion segun Norma VDI 2225 (Escala entera 0 a 4)
s_tec_A = np.array([4, 1, 1, 4, 3])
s_eco_A = np.array([3, 2])

X_A = float(np.sum(s_tec_A)) / (4.0 * len(s_tec_A))
Y_A = float(np.sum(s_eco_A)) / (4.0 * len(s_eco_A))

print("\n" + "=" * 65)
print(f"COORDENADAS VDI 2225 (CONCEPTO A): Valor Tecnico X = {X_A:.3f} | Valor Economico Y = {Y_A:.3f}")
print("=" * 65)
```

---

### 3. Implementación Computacional en MATLAB / Octave

```matlab
%% CALCULO DE CONFIABILIDAD SISTEMICA Y EVALUACION MULTICRITERIO
clear; clc;

% 1. Analisis de degradacion de confiabilidad por complejidad
R_nom = 0.90;
k_vector = [2, 4, 6, 8, 10];
R_sistema = R_nom .^ k_vector;

fprintf('============================================================\n');
fprintf('     CONFIABILIDAD EN CADENA SERIE SEGUN COMPLEJIDAD        \n');
fprintf('============================================================\n');
for i = 1:length(k_vector)
    fprintf('  Cadena funcional con k = %2d elementos: R_sys = %6.2f %%\n', ...
            k_vector(i), R_sistema(i) * 100);
end

% 2. Arbol jerarquico de ponderaciones absolutas
w_O1 = 0.50; w_O11 = 0.67; w_C1 = 0.25; w_C2 = 0.75;
w_O12 = 0.33; w_C3 = 1.00;
w_O2 = 0.25; w_C4 = 1.00;
w_O3 = 0.25; w_C5 = 1.00;

w_global = [w_O1 * w_O11 * w_C1; ... % Consumo energia
            w_O1 * w_O11 * w_C2; ... % Consumo lubricante
            w_O1 * w_O12 * w_C3; ... % Mantenimiento
            w_O2 * w_C4;         ... % Capacidad
            w_O3 * w_C5];            % Ergonomia

fprintf('\nSumatoria total de pesos del arbol: %.5f\n', sum(w_global));

% 3. Evaluacion comparativa de variantes
p_A = [10.0; 2.0; 2.0; 10.0; 6.0];
p_B = [ 6.0; 6.0; 6.0;  6.0; 6.0];

Phi_A = w_global' * p_A;
Phi_B = w_global' * p_B;

sigma_A = std(p_A, 1); % Normalizado por M
sigma_B = std(p_B, 1);

fprintf('\n============================================================\n');
fprintf('                 RESULTADOS DE EVALUACION                   \n');
fprintf('============================================================\n');
fprintf('Concepto A -> Indice Global: %.3f | Sigma: %.2f\n', Phi_A, sigma_A);
fprintf('Concepto B -> Indice Global: %.3f | Sigma: %.2f\n', Phi_B, sigma_B);

if any(p_A <= 2.0)
    fprintf('\n[ADVERTENCIA]: Concepto A contiene calificaciones criticas (p_j <= 2.0).\n');
    fprintf('DECISION FINAL: Concepto B seleccionado por robustez y baja varianza.\n');
end

% 4. Evaluacion segun Norma VDI 2225
s_tecnicos_A = [4, 1, 1, 4, 3];
s_costos_A   = [3, 2];

X_A = sum(s_tecnicos_A) / (4.0 * length(s_tecnicos_A));
Y_A = sum(s_costos_A)   / (4.0 * length(s_costos_A));

fprintf('\nCoordenadas VDI 2225 Concepto A: (X = %.3f, Y = %.3f)\n', X_A, Y_A);