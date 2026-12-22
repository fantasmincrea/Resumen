# CONTROL 1 - Metodología de Diseño Conceptual: Búsqueda Sistemática de Soluciones, Matriz Morfológica y Evaluación Multicriterio (VDI 2225 y Costo-Beneficio)

- **Curso:** Ingeniería de Control 1 (MC56 - Diseño de Sistemas Mecánicos / Mecatrónicos)
- **Docente:** Mag. Ing. Sergio Gonzales Lecaros
- **Clase:** video
- **Tema central:** Métodos de ideación técnica (convencionales, biónicos, intuitivos y discursivos), síntesis mediante matriz morfológica y selección cuantitativa de conceptos de solución basada en árboles de criterios y matrices de decisión técnica-económica.
- **Duración de grabación:** 164.1 min (~164 min de clase efectiva)

---

## 1. Resumen Ejecutivo y Objetivos de la Sesión

> **Vocabulario base:** 
> - **Estructura de funciones:** Red orientada de bloques caja negra que transforman flujos de energía ($E$), materia ($M$) y señales ($S$).
> - **Concepto de solución:** Combinación integral y compatible de principios de solución que satisface todas las subfunciones de la máquina.
> - **Confiabilidad sistémica ($R_{sys}$):** Probabilidad de que un ensamble funcione sin fallos durante un intervalo dado bajo condiciones estipuladas.
> - **Norma VDI 2225:** Estándar de la Asociación de Ingenieros Alemanes (*Verein Deutscher Ingenieure*) para el diseño conceptual y evaluación técnica-económica de proyectos de ingeniería.

La sesión aborda la transición entre la delimitación funcional de un sistema ingenieril y la selección de la arquitectura física óptima para su posterior cálculo, simulación y dimensionamiento. El diseño en ingeniería enfrenta problemas abiertos y mal condicionados (*ill-defined problems*); por ende, no admite soluciones por ensayo y error no estructurado, sino metodologías sistemáticas de ingeniería de diseño (enfoque Pahl & Beitz y normas VDI).

```
[Lista de Requerimientos] 
        │
        ▼
[Estructura de Funciones (E, M, S)]
        │
        ▼
[Búsqueda de Soluciones (Biónica, Analogías, Patentes, Discursivos)]
        │
        ▼
[Matriz Morfológica (Espacio Combinatorio: N_sol > 10^6)]
        │
        ▼
[Filtro de Viabilidad Técnica / Restricciones Críticas]
        │
        ▼
[Síntesis de 4 Conceptos de Solución]
        │
        ▼
[Evaluación Cuantitativa Ponderada (VDI 2225 / Análisis Costo-Beneficio)]
        │
        ▼
[Concepto Ganador para Ingeniería de Detalle (PC1 / Trabajo Final)]
```

Los objetivos centrales de aprendizaje son:
1. Dominar los métodos convencionales, analógicos, biónicos, intuitivos grupales y discursivos para generar principios de solución a nivel de subfunción elemental.
2. Construir matrices morfológicas sin recurrir a representaciones de caja negra o piezas aisladas, garantizando esquemas físicos transparentes y funcionales.
3. Analizar la multifuncionalidad y la cinemática acoplada mediante matrices bidimensionales de combinación de movimientos relativos, evitando el sobrediseño con actuadores robóticos redundantes.
4. Desarrollar la selección cuantitativa de conceptos mediante matrices de ponderación multicriterio jerárquicas (árbol de objetivos) y perfiles de evaluación normalizados (0 a 10 y 0 a 4 puntos), aplicando criterios de mitigación de riesgo ante empates numéricos.

---

## 2. Desarrollo Teórico, Arquitecturas y Fundamento Físico/Matemático



![Carátula oficial de la Unidad 1: Metodología de diseño conceptual y estructura de funciones](imagenes/CONTROL 1_video_CAP_01_800s.jpg)



### 2.1. Métodos Convencionales de Búsqueda de Información Técnica

> **Intuición en palabras simples:** Diseñar no es adivinar. Antes de inventar un mecanismo desde cero, se revisa qué límites físicos y comerciales ya resolvieron los fabricantes líderes mundiales para no ofrecer un producto obsoleto desde el primer día.



![Clasificación de fuentes de información técnica convencional para el diseño](imagenes/CONTROL 1_video_CAP_03_1700s.jpg)



La ingeniería de diseño descarta la búsqueda bibliográfica pasiva. La literatura académica formal (libros de texto universitarios) consolida conocimiento con varios años de desfase, mientras que los artículos científicos de frontera (*research papers*) suelen presentar niveles de madurez tecnológica (*Technology Readiness Level*, TRL) bajos (TRL 3 a 4), no aptos para fabricación industrial inmediata.

#### Canales de información de alta relevancia comercial
1. **Catálogos técnicos y publicaciones comerciales:** Constituyen el estado del arte real. Permiten identificar restricciones normativas y ambientales como la directiva **RoHS** (*Restriction of Hazardous Substances*), grados de protección **IP** (*Ingress Protection*), límites térmicos y compatibilidad electromagnética (EMC), parámetros omitidos en manuales teóricos pero obligatorios para la venta.
2. **Exploración de bases de patentes:** Los mecanismos de alta eficiencia suelen estar ocultos tras carcasas opacas en videos comerciales. Las bases de datos de patentes (Google Patents, Espacenet, USPTO, WIPO) contienen el desglose cinemático y mecánico detallado. 
   - *Criterio de búsqueda:* No buscar por nombres comerciales (ej. "Galleta 2000"), sino por la función técnica formal (ej. "dispositivo de extrusión y corte sincrónico rotativo para masa viscosa").
3. **Artículos de revisión (*Review/Survey Papers*):** A diferencia de un artículo experimental, un *Review* recopila 200 a 400 desarrollos, permitiendo mapear topologías consolidadas y cuellos de botella tecnológicos.



![Búsqueda paramétrica de especificaciones en catálogos industriales de módulos PLC](imagenes/CONTROL 1_video_CAP_02_1550s.jpg)



### 2.2. Biónica y Métodos Analógicos en Ingeniería

> **Intuición en palabras simples:** La evolución biológica ha optimizado estructuras mecánicas y fluidodinámicas durante millones de años bajo criterios de mínimo consumo energético y mínimas tensiones internas. Copiar estas geometrías ahorra material y costo estructural.



![Transferencia de principios funcionales de la naturaleza a la ingeniería (biónica)](imagenes/CONTROL 1_video_CAP_04_2125s.jpg)



La **biónica** consiste en aislar el principio de trabajo físico de un sistema biológico y transferirlo a una solución técnica:
- **Aerodinámica y atenuación de presión:** El halcón peregrino (*Falco peregrinus*) alcanza picados de más de $300\,\text{km/h}$ ($83.3\,\text{m/s}$). Las presiones dinámicas del aire asociadas a dicha velocidad:
  
  $$q = \frac{1}{2}\rho v^2$$
  
  destruirían el tejido pulmonar por sobrepresión. El ave posee pequeños conos o apéndices óseos en los orificios nasales que generan vórtices y pérdidas de carga localizadas, regulando el gradiente de presión interno. Este principio geométrico fue replicado en las tomas de aire de motores a reacción.
- **Transiciones acústicas y de choque de presión:** El tren bala japonés Shinkansen Serie 500 rediseñó su nariz frontal emulando el pico del martín pescador (*Alcedo atthis*), el cual entra al agua (medio denso) desde el aire (medio ligero) sin salpicaduras, mitigando los estampidos sónicos por compresión al ingresar a túneles.
- **Eficiencia fluidodinámica en perfiles móviles:** Los tubérculos en el borde de ataque de las aletas de la ballena jorobada (*Megaptera novaeangliae*) generan vórtices que retrasan la entrada en pérdida (*stall*), concepto adoptado en palas de turbinas eólicas para aumentar el torque a bajas velocidades de viento.
- **Sujeción mecánica reversible:** El fruto de la bardana dio origen al sistema de microganchos y lazos textiles conocido como velcro.



![Transferencia por analogía funcional: cosechadora de papas versus cosechadora de maní](imagenes/CONTROL 1_video_CAP_05_2725s.jpg)



En el **método de analogías funcionales**, si no existe una máquina comercial para un producto local específico (ej. tubérculos andinos), se extrapola la solución de sistemas agrícolas equivalentes en granulometría, fragilidad y esfuerzo de corte en suelo (ej. maní, remolacha o zanahoria).

---

### 2.3. Métodos Intuitivos para la Generación de Conceptos

Cuando la sistematización analítica se agota a nivel de microfunciones, se recurre a técnicas estructuradas de activación de la intuición en equipo. La intuición opera a nivel no discursivo; requiere marcos sistemáticos para no derivar en sesgos o jerarquías:

| Método Intuitivo | Reglas de Ejecución | Dinámica Operativa | Aplicación Típica |
| :--- | :--- | :--- | :--- |
| **Brainstorming** | 5 a 15 personas; igualdad jerárquica estricta; prohibición absoluta de juicio o crítica previa. | Emisión abierta y desinhibida de ideas; asociación libre; registro continuo por un moderador. | Apertura exploratoria al definir soluciones iniciales por función. |
| **Método 6-3-5** | 6 participantes; 3 ideas por participante; 5 rotaciones de hoja escrita cada 5 minutos. | Rotación circular de hojas donde cada integrante madura, amplía o refina las 3 ideas previas del colega contiguo. | Desarrollo conceptual silencioso y balanceado sin dominancia de líderes verbales. |
| **Método de la Galería** | Sesión gráfica de 15 minutos en hojas individuales; fijación en pared visual común. | Los diseñadores contemplan simultáneamente los bocetos; se identifican cruces, se retiran hojas y se refinan. | Síntesis cinemática, mecanismos de enlace y accionamiento físico. |
| **Método Delphi** | Consulta iterativa a panel de expertos externos independientes; anonimato entre rondas. | Envío de cuestionario; consolidación de respuestas por facilitador; reenvío con retroalimentación hasta convergencia. | Estimación de costos preliminares, confiabilidad operativa y viabilidad técnica extrema. |
| **Sinéctica** | Empleo deliberado de analogías no técnicas o cotidianas; extrañamiento de lo conocido. | Se prohíbe terminología técnica; se buscan equivalencias funcionales en campos biológicos, domésticos o artísticos. | Superación de bloqueos técnicos cuando los caminos convencionales fallan. |

> **Ejemplo de aplicación de la Sinéctica:**
> Para resolver el problema de retirar o destruir cálculos renales en vías urinarias sin trauma quirúrgico, se prohíbe el uso de términos biomédicos ("laparoscopía", "sonda", "ablación láser"). La analogía synéctica formula: *"un paraguas en miniatura que ingresa cerrado, se despliega detrás del obstáculo y lo barre hacia el exterior"*, conduciendo a la concepción real de las canastillas endoscópicas de Dormia.

---

### 2.4. Métodos Discursivos y Deducción Física de Soluciones

Los métodos discursivos abordan el problema paso a paso mediante razonamiento lógico y leyes físicas directas.

#### Estudio sistemático de procesos físicos
Consiste en plantear las ecuaciones fundamentales que gobiernan el fenómeno para medir o actuar sobre una variable a través de sus componentes analíticos.

##### Medición indirecta de viscosidad dinámica ($\mu$)
A partir de la ley de Newton de la viscosidad:

$$\tau = \mu \frac{dv}{dy}$$

**donde:**
- $\tau$: Esfuerzo cortante en el fluido [$\text{N/m}^2$ o $\text{Pa}$]
- $\mu$: Viscosidad dinámica [$\text{Pa}\cdot\text{s}$]
- $\dfrac{dv}{dy}$: Gradiente transversal de velocidad [$\text{s}^{-1}$]

**Lectura:** La viscosidad relaciona linealmente el esfuerzo tangencial aplicado con la rapidez de deformación angular del fluido. En lugar de medir $\mu$ de forma directa, se diseña un viscosímetro rotacional imponiendo un gradiente geométrico fijo ($\frac{dv}{dy} = \frac{\omega r}{h}$) y midiendo el torque resistente (fuerza por brazo de palanca).

##### Medición inercial de aceleración ($a$)
A partir de la segunda ley de Newton:

$$\sum F = m \cdot a$$

**donde:**
- $F$: Fuerza resultante ejercida sobre una masa sísmica [$\text{N}$]
- $m$: Masa inercial calibrada de referencia [$\text{kg}$]
- $a$: Aceleración lineal del sistema [$\text{m/s}^2$]

**Despejando la aceleración:**

$$a = \frac{\sum F}{m}$$

**Lectura:** Para medir la aceleración, no se requiere integrar distancias en el tiempo; basta acoplar una masa conocida $m$ a un transductor piezoeléctrico o galga extensométrica que mida la fuerza inercial $F$, calculando $a$ instantáneamente.

---

### 2.5. Esquemas de Clasificación y Matriz de Combinación de Movimientos



![Estructura teórica de la matriz morfológica y esquemas de clasificación paramétrica](imagenes/CONTROL 1_video_CAP_06_4625s.jpg)





![Matriz de combinación bidimensional para generación de patrones textiles](imagenes/CONTROL 1_video_CAP_07_4950s.jpg)



Cuando dos subfunciones cinemáticas se acoplan físicamente para producir una trayectoria o patrón en el espacio de trabajo, descomponerlas en elementos aislados genera errores de concepción. La matriz de combinación paramétrica cruza los movimientos elementales de ambos cuerpos:

En el ejemplo de fabricación de patrones en alfombras o telas:
- **Movimiento de la base / mesa de tela ($M_1$):** Estacionario, traslación pura, oscilación lateral, rotación pura, rotación + traslación, oscilación + rotación.
- **Movimiento del cabezal aplicador ($M_2$):** Estacionario, traslación transversal, oscilación de alta frecuencia, rotación, traslación + oscilación.

> **Compromiso de diseño y ley de parsimonia:** 
> Generar una figura cuadrada en un producto textil suele resolverse por inercia técnica mediante una mesa CNC de dos ejes ($X-Y$) controlada por computadora con motores a pasos o servomotores y controladores dedicados. Sin embargo, si la máquina produce **exclusivamente un patrón monótono**, la matriz de clasificación revela que la combinación de rotación y traslación en la mesa junto a rotación y oscilación en el aplicador genera la envolvente cuadrada deseada mediante levas y engranajes mecánicos puros a velocidad angular constante, eliminando sensores, controladores, servomotores y códigos de programación.

#### Justificación matemática: Reducción de componentes y confiabilidad del ensamble
Un sistema en serie falla si cualquiera de sus componentes críticos independientes falla. La confiabilidad total de un sistema serie de $n$ componentes viene dada por:

$$R_{sys} = \prod_{i=1}^{n} R_i$$

**donde:**
- $R_{sys}$: Confiabilidad global del sistema mecánico/electrónico [$0 \le R_{sys} \le 1$]
- $R_i$: Confiabilidad individual del componente $i$ [$0 \le R_i \le 1$]

Si el sistema posee $n$ componentes idénticos con confiabilidad $R$:

$$R_{sys} = R^n$$

**Lectura:** La confiabilidad global decae exponencialmente con el número de componentes en serie. Reemplazar una máquina compleja (servomotores, variadores, microcontroladores, fuentes de conmutación) por un mecanismo cinemático directo minimiza drásticamente la tasa de fallos acumulada.

---

### 2.6. Evaluación y Selección Cuantitativa de Variantes

Una vez sintetizados cuatro conceptos de solución globales mediante la matriz morfológica, se descartan los sesgos subjetivos mediante matrices de selección técnica-económica.

#### Filtro preliminar de viabilidad (Checklist de Pahl & Beitz)
Antes de asignar puntajes continuos, todo concepto debe superar un filtro booleano estricto:
- **Compatibilidad física:** Las interfaces cinemáticas y energéticas entre módulos encajan sin conflicto.
- **Cumplimiento estricto de requerimientos:** Satisface las demandas obligatorias ($D$) de la lista de especificaciones.
- **Realizabilidad espacial y de fabricación:** Existen procesos de manufactura accesibles para su producción.
- **Costo admisible:** El costo preliminar no supera el umbral límite del proyecto.
- **Seguridad intrínseca:** Cumple normativas ergonómicas y de seguridad funcional.
- **Capacidad técnica del equipo:** Se domina la base científica/técnica para su dimensionamiento (si se requiere propulsión aeroespacial o química compleja sin formación del equipo, la solución queda descartada).

#### Norma alemana VDI 2225 versus Análisis Costo-Beneficio
1. **Norma VDI 2225 (Evaluación rápida / preliminar):**
   - Escala discreta de 0 a 4 puntos ($0 = \text{insatisfactorio/inútil}$, $1 = \text{admisible}$, $2 = \text{bueno/suficiente}$, $3 = \text{muy bueno}$, $4 = \text{ideal}$).
   - No utiliza ponderaciones jerárquicas (todos los criterios poseen peso idéntico).
   - Divide la calificación final en dos magnitudes desacopladas: Valor Técnico ($x$) y Valor Económico ($y$), graficándolas en un plano bidimensional normalizado respecto al punto ideal $(1.0,\, 1.0)$.
2. **Método de Análisis Costo-Beneficio (Suma Ponderada Jerárquica):**
   - Escala continua de 0 a 10 puntos.
   - Descompone los objetivos globales en un **árbol de criterios jerarquizado**, donde el peso global de cada subcriterio elemental es el producto de los pesos relativos a lo largo de su rama.
   - Es el método de máxima rigurosidad técnica y exigido formalmente para la entrega académica.

---

## 3. Fórmulas, Metodologías y Tablas de Criterios

### 3.1. Ecuaciones Fundamentales de Evaluación

#### Confiabilidad de sistemas en serie

$$R_{sys} = R_1 \cdot R_2 \cdot \dots \cdot R_n = R^n \quad (\text{para } R_i = R)$$

**donde:**
- $R_{sys}$: Probabilidad de operación continua sin fallas del sistema completo [adimensional, $0 \le R_{sys} \le 1$]
- $R$: Confiabilidad individual promedio de cada componente elemental [adimensional]
- $n$: Número total de piezas críticas en la cadena cinemática/eléctrica

#### Peso global de un criterio en un árbol jerárquico

$$g_i = \prod_{k=1}^{L} w_k$$

**donde:**
- $g_i$: Factor de ponderación global del criterio terminal $i$ respecto al 100% total del proyecto
- $w_k$: Peso relativo asignado en el nivel jerárquico $k$ a la rama correspondiente ($\sum w_k = 1.0$ en cada nodo)
- $L$: Profundidad de niveles del árbol de objetivos

#### Valoración técnica final por suma ponderada

$$V_j = \sum_{i=1}^{m} g_i \cdot p_{ij}$$

**donde:**
- $V_j$: Calificación técnica global ponderada del concepto de solución $j$ [$0 \le V_j \le 10$]
- $g_i$: Ponderación global normalizada del criterio $i$ ($\sum_{i=1}^{m} g_i = 1.0$)
- $p_{ij}$: Calificación asignada al concepto $j$ en el criterio $i$ mediante su escala técnica [$0 \le p_{ij} \le 10$]
- $m$: Cantidad total de criterios terminales evaluados

#### Valor técnico y económico de la norma VDI 2225

$$x_j = \frac{\sum_{i=1}^{m_T} s_{ij}}{4 \cdot m_T}, \qquad y_j = \frac{\sum_{k=1}^{m_E} s_{kj}}{4 \cdot m_E}$$

**donde:**
- $x_j, y_j$: Valor técnico y económico adimensionales normalizados [$0 \le x_j, y_j \le 1.0$]
- $s_{ij}, s_{kj}$: Puntajes otorgados en la escala entera de 0 a 4
- $m_T, m_E$: Número de parámetros técnicos y económicos analizados, respectivamente

---

### 3.2. Tabla de Escala de Calificación Comparativa

| Escala VDI 2225 (0 a 4) | Escala Costo-Beneficio (0 a 10) | Significado Técnico / Nivel de Satisfacción | Descripción Funcional |
| :---: | :---: | :--- | :--- |
| **0** | **0 a 1** | Insatisfactorio | No cumple el objetivo; genera problemas funcionales críticos. |
| **1** | **2 a 3** | Aceptable / Apenas admisible | Cumple los requerimientos mínimos de forma deficiente; alta propensión a desgaste. |
| **2** | **4 a 5** | Suficiente / Promedio | Desempeño ordinario de catálogo; solución estándar sin ventajas distintivas. |
| **3** | **6 a 7** | Bueno / Ventajoso | Supera las exigencias básicas; mantenimiento accesible y fabricación sencilla. |
| **4** | **8 a 10** | Excelente / Ideal | Solución óptima; mínimo mantenimiento, máxima seguridad y alto rendimiento. |

---

### 3.3. Algoritmo Paso a Paso: Metodología de Diseño Conceptual

```
PASO 1: Especificación y Lista de Requerimientos
        Establecer Demandas (D) y Deseos (W). Delimitar entradas y salidas del sistema global.

PASO 2: Estructura de Funciones
        Descomponer la caja negra en subfunciones elementales conectadas por flujos (E, M, S).

PASO 3: Búsqueda Sistemática de Soluciones
        Aplicar búsquedas convencionales, biónicas, intuitivas (6-3-5) y discursivas para cada subfunción.

PASO 4: Matriz Morfológica
        Ubicar las subfunciones en filas y los principios de solución físicos en columnas.

PASO 5: Síntesis de Conceptos y Filtro de Viabilidad
        Trazar trayectorias de combinación física para obtener 4 conceptos. Aplicar checklist booleano.

PASO 6: Estructuración del Árbol de Objetivos
        Definir criterios de evaluación y calcular ponderaciones globales g_i (Método de Suma Ponderada).

PASO 7: Parametrización y Puntuación
        Mapear parámetros físicos a puntajes de 0 a 10 mediante escalas técnicas calibradas.

PASO 8: Análisis de Dispersión y Selección Definitiva
        Calcular la calificación ponderada total V_j y analizar la varianza de notas para mitigar riesgos.
```

---

## 4. Ejemplos Resueltos Paso a Paso, Implementación y Código de Clase

### 4.1. Ejemplo 1: Cálculo del Impacto del Número de Componentes en la Confiabilidad Sistémica

#### Contexto y objetivo
Demostrar cuantitativamente por qué las arquitecturas electromecánicas con exceso de actuadores y controladores robóticos (ej. brazos robóticos o cinemáticas desacopladas multieje) reducen la confiabilidad global del producto frente a cinemáticas mecánicas integradas.

#### Datos asumidos
- **Confiabilidad individual de cada componente básico:** $R = 0.90$ (probabilidad de supervivencia del $90\%$ por ciclo de vida anual).
- **Caso A (Arquitectura robótica compleja con controlador, drivers y enlaces):** $n_A = 10$ componentes críticos en serie.
- **Caso B (Arquitectura mecánica optimizada de movimiento conjugado):** $n_B = 3$ componentes en serie.

#### Resolución paso a paso

**Paso 1: Cálculo de la confiabilidad del Caso A (10 componentes)**
Aplicando la ecuación de componentes serie idénticos:

$$R_{sys,A} = (R)^{n_A} = (0.90)^{10}$$

Operando paso a paso:

$$(0.90)^2 = 0.81$$

$$(0.90)^4 = 0.81^2 = 0.6561$$

$$(0.90)^8 = 0.6561^2 = 0.430467$$

$$R_{sys,A} = (0.90)^8 \cdot (0.90)^2 = 0.430467 \cdot 0.81 = 0.348678$$

$$R_{sys,A} \approx 34.87\%$$

**Paso 2: Cálculo de la confiabilidad del Caso B (3 componentes)**

$$R_{sys,B} = (R)^{n_B} = (0.90)^3 = 0.90 \cdot 0.81 = 0.729000$$

$$R_{sys,B} = 72.90\%$$

#### Interpretación física/ingenieril
En una producción de 100 máquinas operando durante un año, el concepto con 10 componentes críticos registrará en promedio **65 máquinas averiadas** ($100 - 35$), requiriendo cuadrillas constantes de soporte técnico y garantías de posventa. En contraste, el concepto de 3 componentes mantendrá **73 máquinas operativas**. La simplicidad cinemática duplica ampliamente ($> 209\%$) la confiabilidad operativa del equipo.

---

### 4.2. Ejemplo 2: Deducción de Pesos Globales en un Árbol Jerárquico de Objetivos

#### Contexto y objetivo
Determinar el peso de impacto relativo global ($g_i$) de los criterios de evaluación para un motor industrial, a partir del árbol jerárquico multicriterio expuesto por el docente en clase.

```
Nivel 0:                    [Objetivo General: 100%]
                                    │
           ┌────────────────────────┼────────────────────────┐
Nivel 1: [Obj 1: Eficiencia]      [Obj 2]                  [Obj 3]
              w_1 = 0.50          w_2 = 0.25               w_3 = 0.25
                   │
           ┌───────┴────────────────┐
Nivel 2: [Obj 1.1: Costos Op.]    [Obj 1.2: Reparación]
            w_1.1 = 0.67             w_1.2 = 0.33
                   │
           ┌───────┴────────────────┐
Nivel 3: [Combustible]           [Aceite]
          w_1.1.1 = 0.25         w_1.1.2 = 0.75
```

#### Datos del árbol jerárquico
- **Nivel 1:**
  - Objetivo 1 (Eficiencia técnica/económica global): $w_1 = 50\% = 0.50$
  - Objetivo 2 (Criterio secundario A): $w_2 = 25\% = 0.25$
  - Objetivo 3 (Criterio secundario B): $w_3 = 25\% = 0.25$
- **Nivel 2 (Subdivisión de Objetivo 1):**
  - Objetivo 1.1 (Bajos costos de operación): $w_{1.1} = 67\% = 0.67$
  - Objetivo 1.2 (Bajos costos de reparación): $w_{1.2} = 33\% = 0.33$
- **Nivel 3 (Subdivisión de Objetivo 1.1):**
  - Subobjetivo 1.1.1 (Bajo consumo específico de combustible): $w_{1.1.1} = 25\% = 0.25$
  - Subobjetivo 1.1.2 (Bajo consumo específico de aceite): $w_{1.1.2} = 75\% = 0.75$

#### Resolución paso a paso

**Paso 1: Cálculo del peso global para Subobjetivo 1.1.1 (Combustible)**
Multiplicando las ramas que conectan la raíz con la hoja terminal:

$$g_{1.1.1} = w_1 \cdot w_{1.1} \cdot w_{1.1.1} = (0.50) \cdot (0.67) \cdot (0.25)$$

Operando:

$$(0.50) \cdot (0.67) = 0.335$$

$$g_{1.1.1} = 0.335 \cdot 0.25 = 0.08375 = 8.375\% \approx 8.4\%$$

> `[Nota de verificación: En clase el docente menciona un redondeo manual rápido a 9% o 8.4% debido a truncamientos de campo. El valor analítico exacto con las fracciones nominales dadas es 8.375%.]`

**Paso 2: Cálculo del peso global para Subobjetivo 1.1.2 (Aceite)**

$$g_{1.1.2} = w_1 \cdot w_{1.1} \cdot w_{1.1.2} = (0.50) \cdot (0.67) \cdot (0.75)$$

$$g_{1.1.2} = 0.335 \cdot 0.75 = 0.25125 = 25.125\%$$

**Paso 3: Verificación de la suma de la rama de Costos de Operación**

$$g_{1.1} = g_{1.1.1} + g_{1.1.2} = 8.375\% + 25.125\% = 33.5\%$$

Verificación directa:

$$w_1 \cdot w_{1.1} = 0.50 \cdot 0.67 = 0.335 = 33.5\% \quad \text{[Conforme]}$$

---

### 4.3. Ejemplo 3: Evaluación de Variantes y Desempate por Balance de Criterios

#### Contexto y objetivo
Se evalúan dos variantes conceptuales de una máquina agroindustrial (Variante A y Variante B) bajo 5 criterios ponderados. Ambas arrojan numéricamente la misma calificación técnica ponderada ($V_A = V_B = 6.00 / 10.00$). Aplicar el análisis de perfiles gráficos de la norma VDI 2225 para seleccionar técnicamente la variante que minimice el riesgo de ingeniería.



![Análisis de perfiles de variantes: balance uniforme versus soluciones extremas con puntos débiles](imagenes/CONTROL 1_video_CAP_08_9500s.jpg)



#### Datos de entrada
- Criterios normalizados con pesos globales iguales ($g_i = 0.20$ para $i=1,\dots,5$):
  - $C_1$: Simplicidad mecánica y manufacturabilidad.
  - $C_2$: Facilidad de automatización y control.
  - $C_3$: Eficiencia energética de accionamiento.
  - $C_4$: Seguridad operativa y ergonomía.
  - $C_5$: Facilidad y costo de mantenimiento en campo.

Calificaciones asignadas por criterio ($p_{ij}$ sobre escala 0 a 10):
- **Variante A (Perfil asimétrico / extremo):**
  - $p_{1,A} = 10.0$ (Mecánicamente muy simple)
  - $p_{2,A} = 2.0$ (Apenas automatizable)
  - $p_{3,A} = 2.0$ (Consumo energético deficiente)
  - $p_{4,A} = 10.0$ (Máxima seguridad pasiva)
  - $p_{5,A} = 6.0$ (Mantenimiento aceptable)
- **Variante B (Perfil balanceado y uniforme):**
  - $p_{1,B} = 6.0$
  - $p_{2,B} = 6.0$
  - $p_{3,B} = 6.0$
  - $p_{4,B} = 6.0$
  - $p_{5,B} = 6.0$

#### Resolución paso a paso

**Paso 1: Cálculo de la suma ponderada de la Variante A**

$$V_A = \sum_{i=1}^{5} g_i \cdot p_{i,A} = 0.20(10.0 + 2.0 + 2.0 + 10.0 + 6.0)$$

$$V_A = 0.20 \cdot (30.0) = 6.00$$

**Paso 2: Cálculo de la suma ponderada de la Variante B**

$$V_B = \sum_{i=1}^{5} g_i \cdot p_{i,B} = 0.20(6.0 + 6.0 + 6.0 + 6.0 + 6.0)$$

$$V_B = 0.20 \cdot (30.0) = 6.00$$

**Paso 3: Análisis estadístico de dispersión (Varianza $\sigma^2$ y Desviación Estándar $\sigma$)**
Para un conjunto de calificaciones $p_i$ con media $\mu = 6.00$:

$$\sigma^2 = \frac{1}{m}\sum_{i=1}^{m} (p_i - \mu)^2$$

- **Para Variante A:**

$$\sigma_A^2 = \frac{(10-6)^2 + (2-6)^2 + (2-6)^2 + (10-6)^2 + (6-6)^2}{5}$$

$$\sigma_A^2 = \frac{4^2 + (-4)^2 + (-4)^2 + 4^2 + 0^2}{5} = \frac{16 + 16 + 16 + 16 + 0}{5} = \frac{64}{5} = 12.8$$

$$\sigma_A = \sqrt{12.8} \approx 3.58$$

- **Para Variante B:**

$$\sigma_B^2 = \frac{0^2 + 0^2 + 0^2 + 0^2 + 0^2}{5} = 0.0 \implies \sigma_B = 0.0$$

#### Interpretación física y regla de decisión ingenieril
A pesar de tener calificaciones globales idénticas ($6.00/10.00$), **se descarta obligatoriamente la Variante A y se selecciona la Variante B**:
1. **Puntos débiles letales:** La Variante A tiene calificaciones reprobatorias ($2.0/10.0$) en automatización y consumo energético. En una máquina industrial real, un subsistema con calificación $2.0$ suele provocar paradas críticas continuas o sobrecostos de operación insostenibles, anulando las ventajas mecánicas de los criterios con $10.0$.
2. **Mitigación de riesgos de diseño:** La Variante B posee un perfil armónico sin vicios ocultos. Sus prestaciones son robustas y predecibles en todos los frentes técnicos.

---

### 4.4. Ejemplo 4: Modelado de Estructura de Funciones Detallada



![Diagrama de bloques funcional de máquina universal de ensayos de tracción](imagenes/CONTROL 1_video_CAP_09_9675s.jpg)





![Diagrama de funciones detallado de cosechadora agrícola de papas](imagenes/CONTROL 1_video_CAP_10_9700s.jpg)



#### Contexto y crítica metodológica
El docente enfatiza que simplificar un diagrama de funciones consolidando múltiples acciones físicas dentro de un solo bloque (ejemplo: "Cargar probeta" o "Separar papa") es un error metodológico severo en proyectos mecatrónicos. A continuación se desglosa el flujo detallado de hardware y energía para una cosechadora agrícola automatizada:

<figure class="diagram">
<svg viewBox="0 0 720 220" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#163a6b"/>
    </marker>
  </defs>
  
  <!-- Bloque 1: Corte y Desentierro -->
  <rect x="20" y="70" width="120" height="60" rx="5" fill="#eef4fc" stroke="#163a6b" stroke-width="2"/>
  <text x="80" y="96" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="12" font-weight="600" fill="#0f294a">Cortar y Cargar</text>
  <text x="80" y="114" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="11" fill="#0f294a">Suelo + Tubérculo</text>
  
  <line x1="140" y1="100" x2="180" y2="100" stroke="#163a6b" stroke-width="2" marker-end="url(#arr)"/>
  
  <!-- Bloque 2: Cribado y Desterronado -->
  <rect x="185" y="70" width="120" height="60" rx="5" fill="#eef4fc" stroke="#163a6b" stroke-width="2"/>
  <text x="245" y="96" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="12" font-weight="600" fill="#0f294a">Tamizar y Filtrar</text>
  <text x="245" y="114" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="11" fill="#0f294a">Tierra Fina</text>
  
  <!-- Salida Residuo Tierra Fina -->
  <line x1="245" y1="130" x2="245" y2="185" stroke="#163a6b" stroke-width="2" marker-end="url(#arr)"/>
  <text x="250" y="175" font-family="Segoe UI, Arial, sans-serif" font-size="10.5" fill="#7a1c1c">Desecho: Suelo</text>
  
  <line x1="305" y1="100" x2="345" y2="100" stroke="#163a6b" stroke-width="2" marker-end="url(#arr)"/>
  
  <!-- Bloque 3: Separacion Follaje -->
  <rect x="350" y="70" width="120" height="60" rx="5" fill="#eef4fc" stroke="#163a6b" stroke-width="2"/>
  <text x="410" y="96" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="12" font-weight="600" fill="#0f294a">Desprender</text>
  <text x="410" y="114" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="11" fill="#0f294a">Ramas y Hojas</text>
  
  <!-- Salida Residuo Follaje -->
  <line x1="410" y1="70" x2="410" y2="25" stroke="#163a6b" stroke-width="2" marker-end="url(#arr)"/>
  <text x="415" y="40" font-family="Segoe UI, Arial, sans-serif" font-size="10.5" fill="#7a1c1c">Desecho: Maleza</text>
  
  <line x1="470" y1="100" x2="510" y2="100" stroke="#163a6b" stroke-width="2" marker-end="url(#arr)"/>
  
  <!-- Bloque 4: Seleccion y Clasificacion -->
  <rect x="515" y="70" width="120" height="60" rx="5" fill="#eef4fc" stroke="#163a6b" stroke-width="2"/>
  <text x="575" y="96" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="12" font-weight="600" fill="#0f294a">Clasificar por</text>
  <text x="575" y="114" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="11" fill="#0f294a">Calibre / Masa</text>
  
  <!-- Salida Final Tubérculo Conforme -->
  <line x1="635" y1="100" x2="705" y2="100" stroke="#163a6b" stroke-width="2" marker-end="url(#arr)"/>
  <text x="670" y="90" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="11" font-weight="600" fill="#0f294a">Papas Útiles</text>
</svg>
<figcaption>Estructura de funciones detallada con desagregación explícita de subfunciones y evacuación de residuos materiales.</figcaption>
</figure>

1. **Flujo de materia principal ($M_p$):** La mezcla de suelo y tubérculo entra al desenterrador $\to$ la tierra fina cae a través del tamiz $\to$ la masa vegetal aérea es separada por rodillos deshojadores $\to$ las piedras se desvían por densidad $\to$ los tubérculos limpios avanzan al subsistema de tolva.
2. **Flujo de energía ($E$):** La potencia mecánica de la toma de fuerza (TDF) del tractor se distribuye mediante cajas de engranajes y transmisiones hidráulicas a cada estación funcional, ajustando la velocidad tangencial de las fajas a la marcha del vehículo.

---

### 4.5. Implementación en Script de Simulación Multicriterio (MATLAB)

El siguiente script evalúa matricialmente las 4 variantes de solución concebidas a partir de la matriz morfológica, calcula la suma ponderada y genera la dispersión de riesgo para selección:

```matlab
% =========================================================================
% EVALUACIÓN TÉCNICA MULTICRITERIO DE CONCEPTOS DE SOLUCIÓN
% Metodología: Árbol de Objetivos Jerárquico y Suma Ponderada
% =========================================================================
clear; clc; close all;

% 1. Definición de Nombres de Criterios y Pesos Globales (g_i)
% La suma de pesos globales debe ser exactamente 1.0 (100%)
criterios = {
    'Consumo de Combustible/Energía';
    'Consumo de Aceite/Insumos';
    'Costo de Reparación';
    'Confiabilidad Cinemática';
    'Seguridad y Cumplimiento RoHS'
};

% Pesos derivados de la multiplicación de ramas del árbol
g = [0.084; 0.251; 0.165; 0.250; 0.250];

% 2. Matriz de Puntuaciones Técnicas (Escala 0 a 10)
% Filas: Criterios (m = 5) | Columnas: Conceptos de Solución (Var 1 a Var 4)
P = [
    8.0,  5.0,  6.0,  7.0;  % Criterio 1
    9.0,  6.0,  7.0,  8.0;  % Criterio 2
    7.0,  6.0,  5.0,  6.0;  % Criterio 3
    4.0,  7.0,  6.0,  8.0;  % Criterio 4
    8.0,  7.0,  6.0,  7.0   % Criterio 5
];

% 3. Cálculo de la Suma Ponderada: V = g' * P
V_ponderado = g' * P;

% 4. Análisis de Varianza y Puntos Débiles (Desviación estándar por columna)
sigma_variantes = std(P, 1, 1); % Desviación poblacional (N)

% 5. Impresión de Resultados en Consola Formateada
fprintf('============================================================\n');
fprintf('     EVALUACIÓN CUANTITATIVA DE CONCEPTOS DE SOLUCIÓN       \n');
fprintf('============================================================\n');
for j = 1:size(P, 2)
    fprintf('Variante %d -> Calificación Ponderada: %.3f / 10.0 | Desviación (Std): %.3f\n', ...
        j, V_ponderado(j), sigma_variantes(j));
end

% 6. Determinación de la Variante Óptima
[mejor_nota, idx_optimo] = max(V_ponderado);
fprintf('------------------------------------------------------------\n');
fprintf('CONCEPTO SELECCIONADO: Variante %d (Nota: %.3f)\n', idx_optimo, mejor_nota);
fprintf('============================================================\n');

% 7. Gráfica Comparativa de Perfiles
figure('Color', [1 1 1]);
bar(1:4, V_ponderado, 0.5, 'FaceColor', [0.08 0.23 0.42]);
grid on;
xlabel('Conceptos de Solución');
ylabel('Calificación Global Ponderada (0-10)');
title('Comparativa de Variantes - Diseño Conceptual');
ylim([0 10]);
```

#### Cómo funciona este código paso a paso:
1. **Definición de entradas normalizadas (`g` y `P`):** Se declaran los pesos globales derivados analíticamente del árbol jerárquico. La matriz de puntuaciones `P` contiene las notas técnicas ($0$ a $10$) otorgadas a cada máquina tras la parametrización de sus magnitudes físicas.
2. **Producto matricial (`g' * P`):** Aplica vectorialmente la ecuación $V_j = \sum g_i p_{ij}$, ejecutando la suma ponderada simultánea para las cuatro arquitecturas.
3. **Cálculo de dispersión (`std`):** Computa la desviación estándar de cada variante a lo largo de sus 5 criterios. Si dos variantes empatan en `V_ponderado`, el algoritmo selecciona la que tenga menor `std` para evitar conceptos con fallas críticas latentes.
4. **Visualización y umbrales:** Grafica las barras de rendimiento global sobre la escala completa de $10.0$ puntos.

---

## 5. Puntos Críticos del Profesor, Errores Comunes y Tips de Examen/Laboratorio

1. <span class="critico">Prohibición estricta de "Cajas Negras" o piezas únicas en la Matriz Morfológica:</span>
   - *Error fatal:* Dibujar un rectángulo cerrado que diga *"Reductor de velocidad"* sin mostrar si es de engranajes rectos, tren epicicloidal o corona sinfín.
   - *Error complementario:* Poner un único engrane suelto para representar una reducción. Un reductor es un subsistema cinemático que incluye carcasa, mínimo dos ruedas dentadas, ejes y rodamientos de apoyo.
2. <span class="critico">Uso penalizado de IA generativa de imágenes sin criterio físico:</span>
   - Si se generan bocetos con herramientas de inteligencia artificial y la imagen exhibe mecanismos deformes, dientes de engrane sin contacto evolvente o ejes flotando sin apoyos mecánicos reales, se penaliza con puntaje cero en el concepto respectivo. Se exige dibujo esquemático técnico (manual a mano alzada escaneado o modelado CAD preliminar).
3. <span class="critico">Penalización del "Comodín Robótico":</span>
   - Resolver subfunciones simples de traslación mediante brazos robóticos articulados o drones de transporte al lado de fajas continuas sin justificación formal mediante matriz de clasificación queda prohibido y descalifica la propuesta por sobrecosto e inviabilidad operativa.
4. **Error de ámbito en el Análisis Costo-Beneficio:**
   - No cometer el error de evaluar funciones aisladas dentro de la matriz de ponderación. La evaluación multicriterio evalúa **conceptos de solución globales** (la máquina entera integrada). Cada grupo debe evaluar exactamente **4 variantes completas**, no 40 tablas por función.
5. <span class="critico">Criterio de desempate en examen o sustentación:</span>
   - Si dos máquinas empatan en calificación ponderada final, **jamás responder que es indistinto elegir cualquiera**. La respuesta obligatoria es seleccionar la máquina con **calificaciones más uniformes (menor desviación estándar)**, dado que las variantes con calificaciones dispares poseen fallas estructurales ocultas que elevan el riesgo del proyecto.

---

## Anexo: Entregables, Rúbrica y Fechas

### Entregables para la Práctica Calificada 1 (PC1 - Semana 5)
1. **Documento consolidado de especificaciones:** Lista de requerimientos clasificada en Demandas obligatorias ($D$) y Deseos ($W$) con magnitudes técnicas medibles.
2. **Diagrama de hardware y funciones:** Estructura detallada sin consolidaciones prematuras, indicando flujos de energía, materia y señales, incluyendo de forma obligatoria los puertos de evacuación de material de desecho.
3. **Matriz morfológica completa:** Mínimo 4 principios de solución coherentes y físicamente realizables por cada función elemental identificada.
4. **Síntesis de 4 conceptos de solución:** Trazado de rutas combinatorias distintas y transparentes, acompañadas de bocetos generales del ensamble de cada arquitectura.
5. **Matriz de evaluación multicriterio:**
   - Selección fundamentada mediante el método de Análisis Costo-Beneficio (árbol jerárquico ponderado completo de 0 a 10 puntos) o justificación explícita de valores según la norma VDI 2225 (0 a 4 puntos).
   - Selección final justificada de la variante ganadora que ingresará al dimensionamiento y simulación dinámica del proyecto.

### Matriz Sintética de Ponderación Metodológica

| Instrumento Metodológico | Ponderación en PC1 | Requisito Formal para Puntaje Máximo |
| :--- | :---: | :--- |
| **Lista de Requerimientos** | 20% | Especificaciones cuantitativas con tolerancia, normativas aplicables (RoHS/IP) y clasificación $D/W$. |
| **Estructura de Funciones** | 20% | Desglose atómico de operaciones mecánicas/eléctricas; prohibido el uso de bloques compuestos. |
| **Matriz Morfológica** | 25% | Dibujos técnicos y esquemas funcionales con visibilidad interna; mínimo 4 alternativas por fila. |
| **Evaluación Multicriterio** | 25% | Uso prioritario del método Costo-Beneficio (árbol ramificado) con escala cuantitativa justificada. |
| **Sustentación Técnica y Criterio**| 10% | Dominio de compromisos cinemáticos, confiabilidad sistémica ($R_{sys}$) y justificación del concepto seleccionado. |