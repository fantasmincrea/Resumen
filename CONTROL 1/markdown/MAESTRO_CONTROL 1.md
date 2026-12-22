# Resumen Maestro y Formulario Completo: Metodología de Diseño Conceptual y Evaluación Multicriterio (Control 1 / Diseño Mecatrónico)

---

## Bloque 1: Arquitectura Funcional y Marco de Diseño Conceptual

### 1. Qué es e intuición ("En sencillo")
El diseño en ingeniería mecatrónica enfrenta problemas mal condicionados (*ill-defined problems*), donde los requerimientos iniciales describen un objetivo global sin especificar la arquitectura interna. En lugar de ensamblar componentes por prueba y error, se aplica una metodología de diseño sistemático (normas VDI 2221 / VDI 2225 y metodología Pahl & Beitz). 

El proceso consiste en transformar un problema general en una "caja negra" que convierte entradas en salidas mediante tres flujos fundamentales: **Energía ($E$)**, **Materia ($M$)** y **Señales ($S$)**. Esta caja se descompone en subfunciones elementales, permitiendo resolver cada desafío técnico por separado antes de integrar la máquina completa.

```
Lista de Requerimientos -> Estructura de Funciones (E, M, S) -> Matriz Morfológica -> Síntesis de Conceptos -> Evaluación y Selección
```

### 2. Fundamentos y Formulación
- **Demandas ($D$):** Requerimientos obligatorios y no negociables que definen la admisibilidad técnica (ej. operar a $220\text{ V}$, peso menor a $50\text{ kg}$). Si una propuesta no cumple una demanda, se descarta.
- **Deseos ($W$):** Metas deseables sujetas a optimización y ponderación cuantitativa (ej. reducir el consumo energético, simplificar el mantenimiento).
- **Flujos de Caja Negra:**
  - Flujo de Energía ($E$): Eléctrica, mecánica, neumática, térmica, etc.
  - Flujo de Materia ($M$): Materia prima bruta, piezas mecanizadas, fluidos, virutas, desechos.
  - Flujo de Señales ($S$): Lecturas de sensores de realimentación, consignas de control, interfaces de usuario.

---

## Bloque 2: Métodos de Exploración Técnica e Ideación

### 1. Qué es e intuición ("En sencillo")
Para encontrar cómo realizar cada subfunción, no se debe depender de la memoria individual. Se aplican técnicas de exploración sistemática divididas en cuatro vías: información técnica de catálogo, principios biológicos comprobados (biónica), razonamiento analítico de leyes físicas (discursivos) y dinámica colaborativa desprovista de sesgos jerárquicos (intuitivos).

### 2. Métodos Convencionales y Biónica
* **Catálogos Industriales y Normativas:** Permiten conocer la viabilidad real comercial, compatibilidad electromagnética (EMC), directivas ambientales (RoHS) y grados de protección hermética y contra polvo (códigos IP).
* **Bases de Patentes:** Análisis cinemático de soluciones protegidas usando términos funcionales formales en lugar de nombres de productos.
* **Biónica e Ingeniería Analógica:** Extracción de soluciones mecánicas o fluidodinámicas optimizadas por la naturaleza:
  - *Mitigación de gradientes de presión:* El halcón peregrino (*Falco peregrinus*) en picada a $v > 300\text{ km/h}$ neutraliza la presión dinámica que colapsaría sus vías respiratorias mediante apéndices óseos cónicos:
    $$q = \frac{1}{2} \rho v^2$$
    donde $q$ es la presión dinámica ($\text{Pa}$ o $\text{N/m}^2$), $\rho$ es la densidad del fluido ($\text{kg/m}^3$) y $v$ es la velocidad relativa ($\text{m/s}$). Este principio regula las tomas de admisión en reactores.
  - *Transición de impedancia acústica:* La geometría del pico del martín pescador (*Alcedo atthis*) permite el ingreso al agua sin ondas de choque de compresión, adaptada en los perfiles nasales de trenes de alta velocidad.
  - *Retraso del desprendimiento de capa límite:* Los tubérculos en las aletas de la ballena jorobada inducen vórtices que evitan la pérdida aerodinámica (*stall*), replicados en álabes de turbinas eólicas.

### 3. Métodos Discursivos: Deducción desde Principios Físicos
Consisten en deducir la topología de un sensor o actuador partiendo de las leyes fundamentales del fenómeno:

#### Medición indirecta de viscosidad dinámica
A partir de la ley de Newton de la viscosidad:
$$\tau = \mu \frac{dv}{dy} \implies \mu = \frac{\tau}{\frac{dv}{dy}}$$
- $\tau$: Esfuerzo cortante inducido ($\text{Pa}$).
- $\mu$: Viscosidad dinámica ($\text{Pa}\cdot\text{s}$).
- $\frac{dv}{dy}$: Gradiente de velocidad transversal ($\text{s}^{-1}$).

Un viscosímetro rotacional impone una geometría angular constante fija ($\omega r / h$) y cuantifica el torque resistente generado por $\tau$, despejando $\mu$ de manera determinista.

#### Medición inercial de aceleración
A partir de la segunda ley de Newton:
$$\sum F = m \cdot a \implies a = \frac{F}{m}$$
- $F$: Fuerza inercial sobre una masa de prueba sísmica calibrada ($\text{N}$).
- $m$: Masa de prueba constante ($\text{kg}$).
- $a$: Aceleración del marco móvil ($\text{m/s}^2$).

En lugar de derivar la posición respecto al tiempo (lo que amplificaría el ruido de alta frecuencia), se instrumenta la fuerza inercial mediante transductores piezoeléctricos o galgas extensométricas.

### 4. Métodos Intuitivos Estructurados

| Método | Reglas de Ejecución | Dinámica Operativa | Aplicación Óptima |
| :--- | :--- | :--- | :--- |
| **Brainstorming** | 5 a 15 personas; supresión absoluta de la crítica; igualdad jerárquica. | Expresión libre y registro de ideas de solución sin evaluación temprana. | Exploración inicial no convergente. |
| **Método 6-3-5** | 6 integrantes; 3 ideas iniciales por hoja; 5 rondas de rotación (5 min/ronda). | Cada diseñador amplía, combina o refina las 3 ideas previas de su compañero por escrito. | Prevención de sesgos y bloqueos causados por líderes de grupo dominantes. |
| **Método de la Galería** | Sesión gráfica de 15 minutos en láminas individuales; exposición mural continua. | Revisión colectiva simultánea de bocetos funcionales; consolidación gráfica en paralelo. | Síntesis de transmisiones mecánicas, bastidores y cinemáticas. |
| **Método Delphi** | Panel de expertos externos; anonimato iterativo estricto; facilitador neutral. | Consulta en rondas de cuestionarios con retroalimentación estadística entre etapas. | Estimación preliminar de viabilidad técnica extrema y costos no comerciales. |
| **Sinéctica** | Empleo deliberado de analogías no técnicas; extrañamiento de lo cotidiano. | Exclusión de vocabulario técnico convencional para descubrir principios físicos equivalentes. | Desbloqueo conceptual frente a cuellos de botella tecnológicos. |

---

## Bloque 3: Síntesis Morfológica, Cinemática Acoplada y Confiabilidad Sistémica

### 1. Qué es e intuición ("En sencillo")
Una vez listadas las subfunciones y los principios de solución, se construye la **matriz morfológica**. Las subfunciones se colocan en las filas y los principios de solución en las columnas. Al trazar trayectorias que conectan un principio por fila, se obtienen arquitecturas completas del sistema.

Sin embargo, el diseño no debe sobredimensionarse usando actuadores motorizados redundantes si el movimiento puede resolverse mecánicamente. A menor número de piezas en serie, menor probabilidad de falla y mayor confiabilidad global.

### 2. Matrices Cinemáticas de Movimiento Relativo y Parsimonia
Cuando dos componentes deben generar un patrón coordinado en el plano (ej. traslación y aplicación en una máquina de manufactura), existen dos opciones de ingeniería:
1. Diseñar una mesa $X-Y$ gobernada por 2 o 3 servomotores con controladores de posición dedicados y lazos cerrados de control digital.
2. Analizar una matriz bidimensional de movimientos relativos donde la base rota/traslada uniformemente y el cabezal oscila mediante acoplamiento mecánico directo (levas o trenes de engranajes).

Si el producto ejecuta un patrón fijo, la segunda opción reduce costos electrónicos, programación y puntos de falla.

### 3. Modelo Matemático de Confiabilidad Sistémica
En una arquitectura donde la falla de cualquier elemento detiene la máquina completa, la confiabilidad total se modela como un sistema en serie de componentes estocásticamente independientes:

$$R_{sys} = \prod_{i=1}^{n} R_i$$

Para componentes de confiabilidad promedio idéntica $R_i = R$:

$$R_{sys} = R^n$$

- $R_{sys}$: Confiabilidad total del sistema ($0 \le R_{sys} \le 1$, adimensional). Representa la probabilidad de que la máquina opere sin fallas críticas durante un ciclo de servicio.
- $R_i$: Confiabilidad individual de cada componente básico ($0 \le R_i \le 1$).
- $n$: Número total de componentes críticos conectados en serie funcional.

#### Análisis de Degradación Exponencial
Si se tienen componentes con confiabilidad del 90% ($R = 0.90$):
- Para una arquitectura integrada de $n = 3$ componentes:
  $$R_{sys} = 0.90^3 = 0.729 \implies 72.9\%$$
- Para una arquitectura compleja desglosada con $n = 10$ elementos en serie:
  $$R_{sys} = 0.90^{10} \approx 0.3487 \implies 34.87\%$$

Reducir el número de componentes mediante integración cinemática y parsimonia duplica la disponibilidad operativa del equipo sin incrementar el costo de los componentes individuales.

---

## Bloque 4: Evaluación Multicriterio y Selección de Variantes

### 1. Qué es e intuición ("En sencillo")
De los cientos de combinaciones posibles en una matriz morfológica, se descartan las soluciones inviables mediante un checklist booleano (pasa/no pasa) para conservar 4 conceptos de solución viables. 

Para seleccionar la mejor opción sin sesgos personales, se compara el desempeño técnico frente a los requerimientos usando dos herramientas:
- **VDI 2225:** Evaluación rápida sin pesos jerárquicos (escala 0 a 4) que genera un plano técnico-económico.
- **Análisis Costo-Beneficio (Suma Ponderada Jerárquica):** Descompone los objetivos en un árbol donde cada rama reparte un porcentaje del 100%, evaluando de 0 a 10 cada criterio terminal.

### 2. Filtro Preliminar Booleano (Pahl & Beitz)
Antes de asignar puntajes, cada concepto debe cumplir:
1. **Compatibilidad:** Interconexión física y de flujos sin incompatibilidad física entre módulos.
2. **Cumplimiento de Demandas ($D$):** Satisfacción total de los límites estrictos del problema.
3. **Manufacturabilidad:** Factibilidad técnica real en los talleres o proveedores disponibles.
4. **Costo admisible:** El costo preliminar no rebasa el presupuesto fijado.
5. **Seguridad y Ergonomía:** Mitigación de riesgos operacionales bajo normativa vigente.
6. **Competencia técnica del equipo:** Viabilidad de cálculo y puesta en marcha con los conocimientos disponibles.

### 3. Formulación Matemática de los Métodos de Selección

#### Método A: Norma VDI 2225 (Plano de Decisión Adimensional)
Evalúa aspectos técnicos y económicos en escala discreta de 0 a 4:
- $0$: Insatisfactorio / Dañino.
- $1$: Apenas admisible / Deficiente.
- $2$: Aceptable / Estándar de mercado.
- $3$: Bueno / Con ventajas de diseño.
- $4$: Ideal / Excelente.

Los valores normalizados técnico ($x_j$) y económico ($y_j$) para el concepto $j$ son:

$$x_j = \frac{\sum_{i=1}^{m_T} s_{ij}}{4 \cdot m_T}, \qquad y_j = \frac{\sum_{k=1}^{m_E} s_{kj}}{4 \cdot m_E}$$

- $s_{ij}, s_{kj}$: Puntajes otorgados en la escala $[0, 4]$.
- $m_T, m_E$: Número total de criterios técnicos y económicos evaluados.
- $x_j, y_j$: Índices adimensionales en el intervalo $[0, 1.0]$. La variante óptima es la más cercana a la coordenada ideal $(1.0, 1.0)$.

#### Método B: Suma Ponderada Jerárquica (Árbol de Objetivos)
El peso global de cada criterio terminal surge de la multiplicación de los pesos locales a lo largo de su rama en el árbol de objetivos:

$$g_i = \prod_{k=1}^{L} w_k$$

- $g_i$: Factor de ponderación global del criterio terminal $i$. Debe cumplirse que $\sum_{i=1}^{m} g_i = 1.0$.
- $w_k$: Peso relativo asignado en el nivel $k$ del árbol para dicha rama ($\sum w_k = 1.0$ en cada bifurcación).
- $L$: Número de niveles de profundidad desde la raíz hasta el criterio terminal.

La valoración técnica final ($V_j$) para la variante $j$ evaluada en una escala $[0, 10]$ es:

$$V_j = \sum_{i=1}^{m} g_i \cdot p_{ij}$$

- $V_j$: Calificación técnica ponderada global ($0 \le V_j \le 10$).
- $p_{ij}$: Calificación técnica puntual del concepto $j$ en el criterio $i$ ($0 \le p_{ij} \le 10$).
- $m$: Número de criterios terminales.

### 4. Cuadro Comparativo de Metodologías de Evaluación

| Criterio | Norma VDI 2225 | Suma Ponderada Jerárquica (Costo-Beneficio) |
| :--- | :--- | :--- |
| **Escala de calificación** | Discreta de 0 a 4 puntos. | Continua o semicontinua de 0 a 10 puntos. |
| **Ponderación de criterios** | Sin ponderación (todos los criterios pesan igual). | Ponderación jerárquica estricta mediante árbol ($\sum g_i = 1.0$). |
| **Desacoplamiento técnico-económico** | Separa el valor técnico ($x$) del económico ($y$). | Puede integrar economía como subrama o analizarse como ratio $V/C$. |
| **Complejidad y tiempo de cómputo** | Rápido, cualitativo, para fases tempranas. | Riguroso, cuantitativo, requerido para justificación final de proyectos. |
| **Representación de resultados** | Diagrama de dispersión 2D hacia $(1.0, 1.0)$. | Índice ponderado global consolidado $V_j$ y análisis de varianza. |

### 5. Criterio de Decisión ante Empates: Análisis de Perfiles y Varianza
Cuando dos variantes obtienen calificaciones globales idénticas ($V_A = V_B$), la decisión se basa en la varianza de las calificaciones:

$$\mu_j = \frac{1}{m} \sum_{i=1}^{m} p_{ij}, \qquad \sigma_j^2 = \frac{1}{m} \sum_{i=1}^{m} (p_{ij} - \mu_j)^2$$

- $\mu_j$: Calificación técnica promedio no ponderada de la variante $j$.
- $\sigma_j^2$: Varianza de los puntajes del concepto $j$.
- $\sigma_j$: Desviación estándar de los puntajes.

#### Regla de Mitigación de Riesgos
- Se descarta la variante con mayor varianza ($\sigma_A \gg \sigma_B$) si incluye calificaciones críticas en el rango deficiente ($p_{ij} \le 2.0$), ya que un punto débil severo (ej. un sistema poco seguro o con alto consumo) puede comprometer el funcionamiento de toda la máquina, a pesar de tener calificaciones altas en otros criterios.
- Se selecciona la variante balanceada ($\sigma^2 \to 0$), que garantiza un desempeño homogéneo y reduce la incertidumbre constructiva.

---

## Bloque 5: Formulario Consolidado y Herramientas Computacionales

### 1. Formulario Matemático Integral

| Ecuación | Variables y Unidades | Contexto de Aplicación |
| :--- | :--- | :--- |
| $$q = \frac{1}{2}\rho v^2$$ | $q$: Presión dinámica ($\text{Pa}$).<br>$\rho$: Densidad del fluido ($\text{kg/m}^3$).<br>$v$: Velocidad relativa ($\text{m/s}$). | Cálculo de cargas de impacto de presión en tomas aerodinámicas y conductos. |
| $$\tau = \mu \frac{dv}{dy}$$ | $\tau$: Esfuerzo cortante ($\text{N/m}^2$).<br>$\mu$: Viscosidad dinámica ($\text{Pa}\cdot\text{s}$).<br>$\frac{dv}{dy}$: Gradiente de deformación angular ($\text{s}^{-1}$). | Dimensionamiento analítico de sensores de torque viscoso y actuadores rotacionales. |
| $$R_{sys} = \prod_{i=1}^n R_i$$ | $R_{sys}$: Confiabilidad total en serie ($[0,1]$).<br>$R_i$: Confiabilidad del componente $i$ ($[0,1]$).<br>$n$: Número de componentes serie. | Evaluación del impacto de la complejidad mecánica en la tasa de fallas del equipo. |
| $$g_i = \prod_{k=1}^L w_k$$ | $g_i$: Peso global del criterio terminal $i$.<br>$w_k$: Peso local del nodo en el nivel $k$.<br>$L$: Profundidad de la rama en el árbol. | Asignación rigurosa de ponderaciones en árboles de criterios jerárquicos. |
| $$V_j = \sum_{i=1}^m g_i p_{ij}$$ | $V_j$: Calificación técnica ponderada ($[0,10]$).<br>$g_i$: Peso global normalizado ($\sum g_i = 1$).<br>$p_{ij}$: Puntaje técnico de la variante $j$ ($[0,10]$). | Selección técnica final de la arquitectura física óptima del proyecto. |
| $$x_j = \frac{\sum s_{ij}}{4 m_T}$$ | $x_j$: Valor técnico normalizado VDI 2225 ($[0,1]$).<br>$s_{ij}$: Puntaje asignado ($[0,4]$).<br>$m_T$: Total de criterios técnicos evaluados. | Mapeo rápido de alternativas en plano 2D para descarte conceptual preliminar. |
| $$\sigma^2 = \frac{1}{m}\sum (p_i - \mu)^2$$ | $\sigma^2$: Varianza de los puntajes técnicos.<br>$\mu$: Media de las notas de la variante.<br>$p_i$: Nota puntual del criterio $i$. | Análisis de dispersión y riesgo técnico ante empates en calificación global. |

---

### 2. Script de Cálculo: Ponderación, Evaluación Multicriterio y Análisis de Riesgo

El siguiente script en Python realiza el cálculo del árbol de objetivos, el cómputo de la suma ponderada para diversas variantes y el análisis estadístico de varianza para resolver empates técnicos:

```python
import numpy as np

# 1. Deducción del peso global de criterios a partir de un árbol jerárquico
# Estructura: Criterio: [(peso_nivel_1, peso_nivel_2, peso_nivel_3)]
arbol_pesos = {
    "Consumo combustible": [0.50, 0.67, 0.25],
    "Consumo aceite":      [0.50, 0.67, 0.75],
    "Costo reparaciones":  [0.50, 0.33, 1.00],
    "Criterio secundario A": [0.25, 1.00, 1.00],
    "Criterio secundario B": [0.25, 1.00, 1.00]
}

g = {}
for crit, ramas in arbol_pesos.items():
    g[crit] = np.prod(ramas)

print("--- PONDERACIONES GLOBALES CALCULADAS (g_i) ---")
for crit, peso in g.items():
    print(f"{crit:25s}: {peso*100:6.3f} %")

# Verificación de norma sumatoria unitaria
sumatoria_g = sum(g.values())
print(f"Sumatoria total de pesos: {sumatoria_g:.4f}\n")

# 2. Evaluación de Variantes y Análisis de Dispersión ante Empates
# Escala técnica de 0 a 10
criterios = list(g.keys())
pesos_vector = np.array([g[c] for c in criterios])

# Variante A: Asimétrica / Con puntos débiles
notas_variante_A = np.array([10.0, 2.0, 2.0, 10.0, 6.0])

# Variante B: Balanceada / Homogénea
notas_variante_B = np.array([6.0, 6.0, 6.0, 6.0, 6.0])

# Suponiendo ponderación uniforme (ejemplo de desempate)
pesos_uniformes = np.ones(len(criterios)) / len(criterios)

V_A = np.dot(pesos_uniformes, notas_variante_A)
V_B = np.dot(pesos_uniformes, notas_variante_B)

var_A = np.var(notas_variante_A)
var_B = np.var(notas_variante_B)

print("--- RESULTADOS DE EVALUACIÓN MULTICRITERIO ---")
print(f"Variante A -> Calificación Ponderada: {V_A:.2f} | Varianza: {var_A:.2f} | Desv. Estándar: {np.sqrt(var_A):.2f}")
print(f"Variante B -> Calificación Ponderada: {V_B:.2f} | Varianza: {var_B:.2f} | Desv. Estándar: {np.sqrt(var_B):.2f}")

# Criterio automatizado de mitigación de riesgo
if np.isclose(V_A, V_B):
    print("\n[ALERTA TÉCNICA]: Empate numérico en puntaje ponderado.")
    if np.any(notas_variante_A <= 2.0) and not np.any(notas_variante_B <= 2.0):
        print("DECISIÓN: Se descarta la Variante A por presentar puntos débiles críticos (p_i <= 2.0).")
        print("SELECCIÓN FINAL: Variante B (Mayor confiabilidad operativa y perfil balanceado).")
```

---

### 3. Equivalente en MATLAB / Octave

```matlab
% Deducción de confiabilidad sistémica para cadenas en serie
R_comp = 0.90;
n_componentes = [3, 5, 10];
R_sys = R_comp .^ n_componentes;

fprintf('--- IMPACTO DEL NÚMERO DE COMPONENTES EN LA CONFIABILIDAD ---\n');
for i = 1:length(n_componentes)
    fprintf('Arquitectura con n = %2d componentes: Confiabilidad = %6.2f %%\n', ...
            n_componentes(i), R_sys(i)*100);
end

% Suma ponderada de variantes con desempate por dispersión
pesos = [0.20, 0.20, 0.20, 0.20, 0.20]';
var_A = [10.0, 2.0, 2.0, 10.0, 6.0]';
var_B = [6.0, 6.0, 6.0, 6.0, 6.0]';

V_A = pesos' * var_A;
V_B = pesos' * var_B;
sigma_A = std(var_A, 1); % Normalizado por N
sigma_B = std(var_B, 1);

fprintf('\n--- EVALUACIÓN TÉCNICA FINAL ---\n');
fprintf('Puntaje V_A = %.2f | Sigma_A = %.2f\n', V_A, sigma_A);
fprintf('Puntaje V_B = %.2f | Sigma_B = %.2f\n', V_B, sigma_B);