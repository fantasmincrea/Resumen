# CONTROL 1 - Simulación y Análisis Dinámico de Mecanismos en Autodesk Inventor

- **Curso:** Ingeniería de Control 1
- **Docente:** Prof. Sergio Gonzales
- **Clase:** shared_screen (Laboratorio 1)
- **Tema central:** Modelado cinemático y dinámico multicuerpo, gestión de grados de libertad (GDL), resolución de mecanismos sobrerestringidos (redundantes) y extracción de cargas inerciales para dimensionamiento de actuadores y análisis por elementos finitos (FEA).
- **Duración de grabación:** 185.8 min (~186 min de clase efectiva)

---

## 1. Resumen Ejecutivo y Objetivos de la Sesión

El diseño de sistemas electromecánicos, robóticos y de automatización exige determinar con exactitud las fuerzas, torques, velocidades y aceleraciones que experimentan los componentes en servicio. Tradicionalmente, el diseño mecánico básico recurre al análisis estático ($\sum \vec{F} = \vec{0}$, $\sum \vec{\tau} = \vec{0}$); sin embargo, este enfoque resulta insuficiente y peligroso para componentes móviles, ya que ignora las cargas inerciales críticas presentes durante el régimen transitorio (arranque, frenado, impacto o cambios bruscos de trayectoria).



![Diapositiva de portada: Lab. 1. Análisis dinámico con Inventor, basado en el texto de referencia de Wasim Younis.](imagenes/CONTROL 1_shared_screen_CAP_01_650s.jpg)



Los objetivos técnico-prácticos abordados en esta sesión son:
1. **Comprender la física del régimen transitorio:** Contrastar el estado de equilibrio estático/estacionario frente a las ecuaciones de Newton-Euler para dimensionar motores y actuadores en base a los picos de aceleración.
2. **Dominar el entorno de Simulación Dinámica (*Dynamic Simulation*) de Autodesk Inventor:** Diferenciar restricciones geométricas de ensamble (*assembly constraints*) de uniones cinemáticas (*kinematic joints*).
3. **Manejar los métodos de inserción de uniones:** Automático, semiautomático (conversión de restricciones) y manual.
4. **Identificar y resolver mecanismos redundantes (sobrerestringidos):** Aplicar el balance entre ecuaciones de equilibrio y grados de libertad para eliminar indeterminaciones estáticas e hiperestaticidad en cadenas cinemáticas cerradas.
5. **Configurar uniones estándar y de contacto avanzado:** Parametrizar pares de revolución, cilíndricos, prismáticos, punto-línea, punto-plano y contactos analíticos 2D en casos prácticos (Péndulo de Newton, mecanismo de retorno rápido Whitworth, corredera-biela-manivela y sistema de árbol de levas con balancín y válvula).

---

## 2. Desarrollo Teórico, Arquitecturas y Fundamento Físico/Matemático

### 2.1. Dinámica Newtoniana vs. Equilibrio Estático en Máquinas

En el régimen estático o a velocidad constante rectilínea sin rotación acelerada, la sumatoria de fuerzas y momentos aplicados sobre un cuerpo rígido es nula:

$$\sum \vec{F} = \vec{0}, \qquad \sum \vec{\tau}_O = \vec{0}$$

No obstante, la peor condición de esfuerzo (*worst-case scenario*) sobre componentes estructurales y eslabones mecánicos ocurre en el **régimen transitorio**, donde la derivada temporal de la velocidad es máxima. De acuerdo con la Segunda Ley de Newton y las ecuaciones de movimiento para un sólido rígido con matriz de inercia $\mathbf{I}_G$ respecto a su centro de gravedad:

$$\sum \vec{F} = m \vec{a}_G = m \frac{d\vec{v}_G}{dt}$$

$$\sum \vec{\tau}_G = \mathbf{I}_G \vec{\alpha} + \vec{\omega} \times (\mathbf{I}_G \vec{\omega})$$

Donde:
- $m$: masa total del cuerpo rígido $[\text{kg}]$.
- $\vec{a}_G$: aceleración lineal del centro de masa $[\text{m/s}^2]$.
- $\vec{v}_G$: velocidad lineal del centro de masa $[\text{m/s}]$.
- $\mathbf{I}_G$: tensor de inercia principal $[\text{kg}\cdot\text{m}^2]$.
- $\vec{\alpha} = \frac{d\vec{\omega}}{dt}$: aceleración angular $[\text{rad/s}^2]$.
- $\vec{\omega}$: velocidad angular $[\text{rad/s}]$.

> **Intuición clave (El pedal de la bicicleta):** Al pedalear a velocidad crucero máxima constante, el ciclista solo entrega torque para vencer la fricción aerodinámica y el rodamiento ($\sum \tau \approx 0$). Sin embargo, en el instante de arranque desde el reposo ($\vec{\omega} = \vec{0}$ a $\vec{\omega} > \vec{0}$), se requiere una aceleración angular $\vec{\alpha}$ muy alta en un lapso breve. La fuerza que el usuario aplica sobre el brazo del pedal se dispara para generar el torque $\tau = I \alpha$. Dimensionar el pedal o el motor eléctrico bajo condiciones estáticas provocaría su falla mecánica por fluencia o fatiga.



![Fundamentos de simulación dinámica: Cargas inerciales transitorias y formulación del coeficiente de restitución.](imagenes/CONTROL 1_shared_screen_CAP_02_1000s.jpg)



### 2.2. Dinámica de Impacto y Coeficiente de Restitución

Cuando dos sólidos entran en colisión, experimentan una variación sustancial de velocidad en un intervalo de tiempo extremadamente reducido ($\Delta t \to 0$). La aceleración promedio (o desaceleración) viene dada por:

$$\vec{a}_{\text{prom}} = \frac{\Delta \vec{v}}{\Delta t}$$

Al aplicar la ecuación del impulso y la cantidad de movimiento lineal:

$$\vec{I}_{\text{imp}} = \int_{t_1}^{t_2} \vec{F}(t) \, dt = m \Delta \vec{v} \implies \vec{F}_{\text{prom}} = m \frac{\Delta \vec{v}}{\Delta t}$$

Si el intervalo de deformación $\Delta t$ es muy pequeño (cuerpos muy rígidos), la fuerza de contacto $F_{\text{prom}}$ adquiere magnitudes gigantescas capaces de inducir falla catastrófica. 

En colisiones unidimensionales, la restitución elástica se cuantifica mediante el **coeficiente de restitución** $C_R$ (o $e$):

$$C_R = \frac{|v_{2f} - v_{1f}|}{|v_{1i} - v_{2i}|} = -\frac{v_{2f} - v_{1f}}{v_{2i} - v_{1i}}$$

Donde:
- $v_{1i}, v_{2i}$: velocidades lineales iniciales de los cuerpos antes del impacto $[\text{m/s}]$.
- $v_{1f}, v_{2f}$: velocidades lineales finales tras la separación $[\text{m/s}]$.
- $C_R = 1$: impacto perfectamente elástico (conservación absoluta de energía cinética mecánica).
- $C_R = 0$: impacto perfectamente inelástico o plástico (los cuerpos quedan adheridos con máxima disipación de energía por calor y deformación permanente).
- $0 < C_R < 1$: impacto viscoelástico real.

### 2.3. Topología de Mecanismos: Cadena Abierta vs. Cadena Cerrada



![Topología de cadenas cinemáticas y problema de redundancia: Sistemas determinados vs. indeterminados.](imagenes/CONTROL 1_shared_screen_CAP_03_2000s.jpg)



1. **Mecanismo de Cadena Abierta:**
   - La cadena de eslabones se ramifica desde una base fija sin cerrar lazos topológicos sobre el entorno o sobre sí misma (por ejemplo, brazos manipuladores robóticos seriales).
   - Su resolución cinemática y dinámica directa es determinista y está estandarizada mediante convenios como el de Denavit-Hartenberg (D-H). Cada unión aporta un grado de libertad independiente y no existen restricciones de lazo cerrado.
2. **Mecanismo de Cadena Cerrada:**
   - La cadena contiene uno o más lazos cerrados continuos que conectan la base con un efector que a su vez interactúa o se restringe contra la tierra/bancada (ejemplo: manivela-biela-corredera, retorno rápido, mecanismos paralelos).
   - Introducen ecuaciones algebraicas no lineales complementarias llamadas **ecuaciones de cierre de lazo**:
     
     $$\sum_{i=1}^{n} \vec{r}_i = \vec{0}$$

### 2.4. Grados de Libertad (GDL) e Hiperestaticidad (Mecanismos Redundantes)

Un sólido rígido aislado en el espacio tridimensional posee $6$ grados de libertad: $3$ traslaciones a lo largo de los ejes ortogonales ($T_x, T_y, T_z$) y $3$ rotaciones alrededor de dichos ejes ($R_x, R_y, R_z$).

Cada unión cinemática (*joint*) introducida entre dos eslabones $i$ y $j$ restringe una cantidad $c_k$ de grados de libertad, permitiendo $f_k$ movimientos relativos, de tal forma que $f_k + c_k = 6$.

El criterio de movilidad espacial de Grübler-Kutzbach establece:

$$M = 6(n - 1) - \sum_{k=1}^{j} c_k = 6(n - 1 - j) + \sum_{k=1}^{j} f_k$$

Donde:
- $M$: movilidad o grados de libertad netos del sistema.
- $n$: número total de eslabones (incluyendo la bancada fija).
- $j$: número total de uniones cinemáticas.
- $c_k$: número de restricciones que impone la unión $k$.
- $f_k$: número de grados de libertad permitidos por la unión $k$.

#### El Problema de la Sobrerrestricción (Redundancia)
Cuando en un mecanismo de cadena cerrada se imponen más restricciones cinemáticas de las requeridas para garantizar la trayectoria ($M_{\text{teórico}} < 1$ o inconsistente), el sistema algebraico de ecuaciones de equilibrio resulta **indeterminado** (más incógnitas de fuerza de reacción en los pares que ecuaciones de equilibrio estático/dinámico disponibles):

$$\text{Número de reacciones incógnita} > \text{Número de ecuaciones de Newton-Euler independientes}$$

> **El dilema físico de la puerta con dos bisagras:**
> Una puerta articulada mediante dos bisagras cilíndricas teóricas alineadas presenta hiperestaticidad. Si ambas bisagras restringen la traslación vertical ($T_z$), la carga vertical total $W = m \cdot g$ se distribuye entre ambas:
>
> $$R_{z1} + R_{z2} = W$$
>
> Como solo existe una ecuación escalar en el eje $Z$, existen infinitas parejas $(R_{z1}, R_{z2})$ que satisfacen el equilibrio. En el mundo ideal de tolerancias cero del CAD, el software no puede discriminar cómo se reparte el peso y emitirá una advertencia de redundancia (*Mechanism is overconstrained*). 
> 
> En la realidad física, las imperfecciones microscópicas de mecanizado, la elasticidad del material y la desalineación provocan que una sola bisagra soporte prácticamente el $100\%$ del peso axial, o que se produzca una distribución dependiente de la rigidez de contacto.
>
> Para que el solucionador dinámico obtenga una **solución única y determinista**, el ingeniero debe liberar las restricciones redundantes (por ejemplo, permitir que una de las bisagras tenga libre el eje axial $T_z$, funcionando como un par de contacto rotacional simple y dejando que la otra bisagra soporte todo el peso).

---

## 3. Fórmulas, Metodologías y Tablas de Criterios

### 3.1. Catálogo de Uniones Cinemáticas Estándar en Simulación Dinámica

Autodesk Inventor clasifica las uniones cinemáticas en estándar (hasta 3 pares de restricción canónica) y no estándar (mecanismos de rodadura, levas, engranajes, etc.).

| Tipo de Unión | Icono / Nombre | GDL Traslación ($T$) | GDL Rotación ($R$) | Restricciones Impuestas ($c_k$) | Aplicación Típica |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Revolución** | *Revolution* | $0$ | $1$ ($R_z$) | $5$ | Bisagras, pernos pasadores, chumaceras axiales. |
| **Prismática** | *Prismatic* | $1$ ($T_x$) | $0$ | $5$ | Correderas en colisa, vástagos de pistones guiados. |
| **Cilíndrica** | *Cylindrical* | $1$ ($T_z$) | $1$ ($R_z$) | $4$ | Cerrojos, ejes pasantes sin retén axial. |
| **Esférica** | *Spherical* | $0$ | $3$ ($R_x, R_y, R_z$) | $3$ | Rótulas de suspensión, juntas homocinéticas esféricas. |
| **Plana** | *Planar* | $2$ ($T_x, T_y$) | $1$ ($R_z$) | $3$ | Bloques deslizantes sobre mesas horizontales. |
| **Punto-Línea** | *Point-Line* | $1$ ($T_x$) | $3$ ($R_x, R_y, R_z$) | $2$ | Pernos guiados en ranuras con holgura angular 3D. |
| **Línea-Plano** | *Line-Plane* | $2$ ($T_x, T_y$) | $2$ ($R_x, R_y$) | $2$ | Aristas cilíndricas en contacto tangencial con placa. |
| **Punto-Plano** | *Point-Plane* | $2$ ($T_x, T_y$) | $3$ ($R_x, R_y, R_z$) | $1$ | Contacto de punta esférica sobre leva o balancín plano. |

### 3.2. Metodología de Flujo de Trabajo en Autodesk Inventor



![Panel de herramientas y etapas del flujo de trabajo en Dynamic Simulation.](imagenes/CONTROL 1_shared_screen_CAP_04_2650s.jpg)



El procedimiento riguroso para implementar una simulación dinámica comprende:
1. **Paso 1: Definición de Entorno y Propiedades Inerciales:**
   - Comprobar que todas las piezas en el entorno de ensamblaje (`.iam`) tengan materiales asignados con densidades correctas para que Inventor compute automáticamente la masa $m$, el centro de gravedad $\vec{r}_G$ y el tensor $\mathbf{I}_G$.
2. **Paso 2: Generación y Depuración de Uniones (*Joints*):**
   - Evaluar si se emplea la conversión automática (*Convert assembly constraints to standard joints*) o la inserción manual.
   - En mecanismos cerrados con redundancias, desactivar la conversión automática y convertir selectivamente o sustituir uniones hiperestáticas por pares con menor grado de restricción (ej. reemplazar Cilíndrica por Punto-Línea).
3. **Paso 3: Cargas Externas e Imposición de Movimiento:**
   - Incorporar gravedad ($\vec{g} = -9.81\,\text{m/s}^2\,\hat{j}$ o según la orientación del ensamble).
   - Asignar fuerzas/torques externos o definir cinemática impuesta en una unión (*Imposed Motion*) mediante funciones polinómicas o curvas spline tabuladas.
4. **Paso 4: Ejecución Numérica y Ajuste de Solucionador:**
   - Definir el tiempo final de simulación $t_f$ y la cantidad de intervalos temporales (*steps*), controlando el paso de integración $\Delta t = t_f / \text{steps}$.
5. **Paso 5: Post-procesamiento en Gráfico de Salida (*Output Grapher*):**
   - Extraer curvas de fuerza de reacción, momentos y potencias para dimensionar rodamientos, actuadores o exportar al entorno de análisis de esfuerzos (FEA) en el instante de máxima solicitación.

---

## 4. Ejemplos Resueltos Paso a Paso, Implementación y Código de Clase

### 4.1. Ejemplo 1: Péndulo de Newton (*Newton's Cradle*)

#### Contexto y Objetivo
Modelar el comportamiento pendular del sistema de esferas suspendidas mediante cuerdas para ilustrar la conversión de restricciones geométricas a uniones cinemáticas, el empaquetamiento de subensamblajes soldados y el bloqueo de grados de libertad parásitos.



![Diapositiva del Ejemplo 1: Péndulos de Newton (Newton's Cradle).](imagenes/CONTROL 1_shared_screen_CAP_05_2675s.jpg)



#### Archivos de Trabajo
- `Newtons-Cradle1.iam` a `Newtons-Cradle4.iam`.

#### Desarrollo Paso a Paso

##### Fase A: Diagnóstico de Conversión Automática (`Newtons-Cradle1.iam`)
1. Abrir el archivo y entrar a la pestaña **Entornos (*Environments*) $\to$ Simulación Dinámica (*Dynamic Simulation*)**.
2. Observar el árbol de simulación: Inventor ejecuta la conversión automática de restricciones estándar. 
3. Identificar las restricciones de ensamble originales:
   - Entre la estructura (*Frame*) y la cuerda (*Rope*): existe una restricción de coincidencia (*Mate*) axial y un punto de apoyo, que el software convierte en una **Unión de Revolución** (1 GDL de rotación).
   - Entre la cuerda y la esfera (*Ball*): existe una restricción de inserción/coincidencia de punto, que el solucionador interpreta como una **Unión Esférica** (3 GDL de rotación: $R_x, R_y, R_z$).
4. Como resultado, el árbol arroja $14$ uniones estándar ($7$ de revolución en la parte superior y $7$ esféricas en la unión cuerda-esfera).



![Entorno de simulación en Newtons-Cradle1: Reconocimiento de 14 uniones automáticas.](imagenes/CONTROL 1_shared_screen_CAP_06_3100s.jpg)





![Detalle de las juntas creadas automáticamente: Juntas esféricas entre cable y bola, y de revolución en el marco.](imagenes/CONTROL 1_shared_screen_CAP_07_3125s.jpg)



##### Fase B: Reducción Topológica por Grupos Soldados (`Newtons-Cradle2.iam` y `Newtons-Cradle3.iam`)
1. En la realidad física, las cuerdas de un péndulo de Newton operan sometidas estrictamente a tracción continua ($T > 0$). No experimentan flexión ni arrugamiento durante la oscilación de pequeña amplitud.
2. Por consiguiente, es técnicamente válido asumir que cada conjunto esfera-cuerda constituye un **único sólido rígido**.
3. En `Newtons-Cradle2.iam`, el autor agrupó previamente las cuerdas y esferas en subensamblajes. El número de uniones estándar en el árbol se reduce drásticamente de $14$ a **$7$ uniones de revolución**, agilizando el cómputo numérico a la mitad.



![Reducción topológica en Newtons-Cradle2: 7 uniones estándar al tratar bola y cuerda como unidad.](imagenes/CONTROL 1_shared_screen_CAP_08_4325s.jpg)



4. En `Newtons-Cradle3.iam`, las uniones no están creadas. Se procede a crear un cuerpo unificado manualmente:
   - En el árbol del modelo o área gráfica, seleccionar la cuerda y, manteniendo pulsada la tecla `Ctrl`, seleccionar la esfera adyacente.
   - Hacer clic derecho y seleccionar **Soldar piezas (*Welded group*)**.
   - Abrir el cuadro de diálogo **Convertir restricciones (*Convert Constraints*)** 

![Captura CAP_09](imagenes/CONTROL 1_shared_screen_CAP_09_4825s.jpg)

.
   - Seleccionar el grupo soldado y el marco superior (*Frame*). 
   - Inventor detecta las restricciones de coincidencia y permite generar una **Unión de Revolución** limpia con 1 solo GDL.



![Asistente semiautomático 'Convertir restricciones' aplicado al grupo soldado.](imagenes/CONTROL 1_shared_screen_CAP_09_4825s.jpg)



##### Fase C: Control de Grados de Libertad en Pares Esféricos (`Newtons-Cradle4.iam`)
1. Al abrir `Newtons-Cradle4.iam`, la unión superior ha sido interpretada como **Unión Esférica** debido a una restricción puntual única con el marco.
2. Al ejecutar la simulación, la esfera oscila de forma compuesta con balanceo lateral parásito fuera del plano funcional $YZ$.
3. Para obligar a que el mecanismo oscile estrictamente en el plano de colisión:
   - Desplegar el árbol de uniones estándar, seleccionar la junta esférica, hacer clic derecho y entrar a **Propiedades (*Properties*)** 

![Captura CAP_10](imagenes/CONTROL 1_shared_screen_CAP_10_5025s.jpg)

.
   - La ventana muestra los 3 grados de rotación: Grado de Libertad 1 ($R_1$), Grado de Libertad 2 ($R_2$) y Grado de Libertad 3 ($R_3$).
   - Analizar las orientaciones de las ternas locales de la unión:
     - Bloquear $R_1$ (evita la torsión del hilo sobre su propio eje directriz).
     - Bloquear $R_2$ (evita la oscilación transversal fuera del plano, tipo columpio desviado).
     - Mantener desbloqueado el grado de libertad $R_3$, el cual coincide con el vector normal al plano de oscilación principal.
   - Al aceptar, la junta esférica queda restringida operativamente como una unión de revolución pura contenida en el plano de trabajo.



![Propiedades de unión esférica en Newtons-Cradle4 y bloqueo manual de grados de libertad parásitos.](imagenes/CONTROL 1_shared_screen_CAP_10_5025s.jpg)



---

### 4.2. Ejemplo 2: Mecanismo de Retorno Rápido Whitworth (*Whitworth Quick Return*)

#### Contexto y Objetivo
Parametrizar manualmente contactos cinemáticos no estándar y contactos analíticos entre superficies cuando la conversión automática de ensamble resulta incompleta o genera bloqueos cinemáticos.



![Vista inicial de Whitworth Quick Return y ventana de inserción de uniones estándar/no estándar.](imagenes/CONTROL 1_shared_screen_CAP_11_5875s.jpg)



#### Archivo de Trabajo
- `Whitworth Quick Return.iam`.

#### Desarrollo Paso a Paso

##### Paso 1: Diagnóstico de Conectividad
1. Ingresar al entorno de simulación dinámica.
2. En **Configuración de simulación (*Simulation Settings*)**, desactivar la opción *Convertir automáticamente restricciones en uniones estándar*, marcando la casilla de confirmación para conservar las uniones generadas previamente 

![Captura CAP_12](imagenes/CONTROL 1_shared_screen_CAP_12_5900s.jpg)

.
3. Al manipular manualmente la manivela motriz (*drive gear*), se evidencia que el perno pasador cilíndrico (*pin*) se mueve en el espacio pero atraviesa libremente la corredera ranurada (*slotted arm*) de color morado sin arrastrarla. La unión perno-ranura no existe.



![Conservación de uniones estándar preexistentes al deshabilitar la conversión automática.](imagenes/CONTROL 1_shared_screen_CAP_12_5900s.jpg)



##### Paso 2: Selección e Inserción de la Unión Deslizamiento Cilíndrico sobre Plano
1. En la barra de herramientas, pulsar **Insertar unión (*Insert Joint*)**.
2. En el menú desplegable, navegar a la categoría de juntas no estándar y seleccionar **Deslizamiento: cilindro sobre plano (*Sliding: Cylinder on Plane*)** 

![Captura CAP_13](imagenes/CONTROL 1_shared_screen_CAP_13_6075s.jpg)

.
3. Configuración de Componentes:
   - **Componente 1 (Plano):** Seleccionar la cara plana interior de la ranura colisa (pieza morada). Se genera automáticamente una terna cartesiana local.
   - **Componente 2 (Cilindro):** Seleccionar la superficie cilíndrica exterior del perno motriz.



![Menú de selección de unión: 'Deslizamiento: cilindro sobre plano' para acoplar el perno a la colisa.](imagenes/CONTROL 1_shared_screen_CAP_13_6075s.jpg)



##### Paso 3: Corrección de Orientación de Sistemas Coordenados Locales
1. Al pulsar *Aplicar*, el mecanismo se traba o produce una distorsión geométrica violenta.
2. **Causa física/geométrica:** El vector director del eje $Y$ de la terna del cilindro se encontraba opuesto en $180^\circ$ respecto a la normal del plano. Inventor intenta hacer coincidir los sistemas de referencia forzando una configuración no armable.
3. **Corrección:** En el cuadro de inserción de la unión, pulsar el botón de inversión de eje coordenado en la terna local del cilindro para que sus orientaciones concuerden. Al presionar *Aplicar*, el perno encaja suavemente en la ranura.

##### Paso 4: Implementación de Contacto Analítico 2D (*2D Contact*)
1. Si se continúa la rotación completa de la corona dentada, el perno sobrepasa el final físico de la colisa atravesando las paredes cerradas del extremo.
2. Para delimitar el recorrido físico real:
   - Seleccionar **Insertar unión $\to$ Contacto 2D (*2D Contact*)**.
   - Seleccionar el perfil curvo del extremo del perno y el arco de cierre de la ranura.
   - Definir rigidez elástica de contacto y amortiguamiento por defecto.
3. Ahora, cuando el mecanismo llega al extremo, el solucionador detecta el choque sólido y frena o transmite la carga de impacto. (Nota: Para continuar el análisis cinemático continuo sin atascos en demostración, la junta de contacto 2D puede suprimirse temporalmente).

---

### 4.3. Ejemplo 3: Mecanismo de Eslabón Deslizante (*Slider Mechanism*) y Solución de Redundancias

#### Contexto y Objetivo
Resolver el bloqueo algebraico por sobrerrestricción en un mecanismo de 4 barras con corredera (cadena cinemática cerrada), transformando las restricciones para garantizar unicidad en las fuerzas de reacción calculadas.



![Presentación del Ejemplo 3: Mecanismo corredera-biela-manivela cerrado y diagnóstico de redundancias.](imagenes/CONTROL 1_shared_screen_CAP_14_6500s.jpg)





![Apertura de Slider-mechanism.iam en el entorno de simulación dinámica.](imagenes/CONTROL 1_shared_screen_CAP_15_6525s.jpg)



#### Archivo de Trabajo
- `Slider-mechanism.iam`.

#### Modelo Cinemático y Balance de Grados de Libertad

<figure class="diagram">
<svg viewBox="0 0 720 220" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#163a6b"/>
    </marker>
  </defs>
  <!-- Bancada Fija 1 -->
  <rect x="50" y="160" width="60" height="20" fill="#bdc3c7" stroke="#2c3e50" stroke-width="2"/>
  <line x1="40" y1="180" x2="120" y2="180" stroke="#2c3e50" stroke-width="2"/>
  
  <!-- Eslabón 1 (Azul / Arm 1) -->
  <line x1="80" y1="160" x2="130" y2="60" stroke="#2980b9" stroke-width="12" stroke-linecap="round"/>
  <circle cx="80" cy="160" r="7" fill="#ffffff" stroke="#163a6b" stroke-width="3"/>
  <circle cx="130" cy="60" r="7" fill="#ffffff" stroke="#163a6b" stroke-width="3"/>
  <text x="75" y="105" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#163a6b">Arm 1</text>
  
  <!-- Eslabón 2 (Verde / Arm 2) -->
  <line x1="130" y1="60" x2="420" y2="90" stroke="#27ae60" stroke-width="12" stroke-linecap="round"/>
  <circle cx="420" cy="90" r="7" fill="#ffffff" stroke="#163a6b" stroke-width="3"/>
  <text x="260" y="65" font-family="Segoe UI, Arial" font-size="13" font-weight="bold" fill="#1e824c">Arm 2</text>
  
  <!-- Eslabón 3 (Rojo / Slider) -->
  <rect x="400" y="75" width="70" height="30" rx="4" fill="#e74c3c" stroke="#c0392b" stroke-width="2"/>
  <circle cx="420" cy="90" r="5" fill="#ffffff" stroke="#c0392b" stroke-width="2"/>
  <text x="435" y="95" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#ffffff">Slider</text>
  
  <!-- Guía Prismática (Gris / Bancada 2) -->
  <rect x="360" y="115" width="220" height="24" fill="#95a5a6" stroke="#7f8c8d" stroke-width="2"/>
  <line x1="360" y1="140" x2="580" y2="140" stroke="#34495e" stroke-width="2"/>
  <text x="470" y="132" font-family="Segoe UI, Arial" font-size="12" font-weight="bold" fill="#2c3e50">Guía Fija</text>
  
  <!-- Flecha de deslizamiento -->
  <line x1="480" y1="90" x2="540" y2="90" stroke="#e67e22" stroke-width="3" marker-end="url(#arr)"/>
  <text x="500" y="80" font-family="Segoe UI, Arial" font-size="11" font-weight="bold" fill="#d35400">Tx</text>
</svg>
<figcaption>Diagrama cinemático de la cadena cerrada: Arm 1 (Revolución a tierra), Arm 2 (Biela acopladora), Slider (Corredera prismática) y Guía fija.</figcaption>
</figure>



![Comparación entre manipulador serial abierto (sin problemas estáticos) y lazo cerrado de cuatro barras.](imagenes/CONTROL 1_shared_screen_CAP_16_6750s.jpg)





![Identificación visual de los componentes en la interfaz CAD.](imagenes/CONTROL 1_shared_screen_CAP_17_6800s.jpg)



##### Paso 1: Conversión Semiautomática de Restricciones
1. En **Dynamic Simulation**, seleccionar **Convertir restricciones (*Convert Constraints*)**.
2. Par 1: Seleccionar el soporte fijo inferior (`Bracket:1`) y el brazo azul (`Arm1:1`). Restricción detectada: *Insert:1*. Inventor propone unión de **Revolución** 

![Captura CAP_18](imagenes/CONTROL 1_shared_screen_CAP_18_6900s.jpg)

. Aceptar.
3. Par 2: Seleccionar `Arm1:1` y `Arm2:1` (brazo verde). Restricción detectada: *Insert:2*. Propone unión de **Revolución**. Aceptar.
4. Par 3: Seleccionar `Arm2:1` (verde) y `Slider:1` (bloque rojo). Inventor detecta *Mate:3* entre ejes cilíndricos y propone unión **Cilíndrica** (permite $1R_z + 1T_z$). Aceptar 

![Captura CAP_19](imagenes/CONTROL 1_shared_screen_CAP_19_6975s.jpg)

.
5. Par 4: Seleccionar `Slider:1` (rojo) y la corredera base gris. Inventor detecta restricción plana y de deslizamiento, proponiendo unión **Prismática** ($1T_x$).
6. En el instante preciso de pulsar *Aplicar* sobre el último par, el lazo cinemático se cierra y aparece de inmediato la advertencia crítica del solucionador:

```text
El mecanismo está sobre-restringido por 2 grados de libertad.
La simulación puede continuar sin cambiar ninguna unión; sin embargo, 
tenga cuidado al analizar las fuerzas de reacción ya que no son únicas.
```



![Conversión semiautomática: Unión de revolución generada entre soporte fijo y Arm 1.](imagenes/CONTROL 1_shared_screen_CAP_18_6900s.jpg)





![Generación del par cilíndrico entre Arm 2 y Slider previo al cierre del lazo.](imagenes/CONTROL 1_shared_screen_CAP_19_6975s.jpg)



##### Paso 2: Análisis de Estado del Mecanismo (*Mechanism Status*)
1. Abrir la herramienta **Estado del mecanismo (*Mechanism Status*)**.
2. En la unión `Cilindrico:3` (acoplamiento entre verde y rojo), el software resalta en color de alerta las rotaciones $R_x$ y $R_y$ como **sobrerestringidas / redundantes**.
3. **Causa analítica:**
   - La guía prismática exterior fija el bloque rojo, impidiendo absolutamente su inclinación en los ejes transversales ($R_x = 0, R_y = 0$).
   - A su vez, el par cilíndrico impuesto por Inventor asume que el brazo verde también bloquea los giros perpendiculares al perno ($R_x = 0, R_y = 0$).
   - Dos componentes rígidos independientes están restringiendo exactamente las mismas rotaciones relativas en el espacio.
   - Resultado: $2$ ecuaciones de momento linealmente dependientes en la matriz de rigidez global $\mathbf{K}$, produciendo un determinante nulo $\det(\mathbf{K}) = 0$ y una indeterminación estática de orden 2.



![Identificación de la unión cilíndrica entre biela y corredera en el asistente de creación.](imagenes/CONTROL 1_shared_screen_CAP_20_9500s.jpg)



##### Paso 3: Resolución de la Redundancia Mediante Cambio a Unión Punto-Línea
Para que el solucionador sea determinista, la unión entre el brazo verde y el bloque rojo debe transmitir la traslación de empuje pero **renunciar al control de las rotaciones**, dejando que la guía prismática sea la única encargada de mantener la alineación del bloque.

1. Se requiere una unión cinemática que proporcione:
   - $3$ grados de rotación libres ($R_x, R_y, R_z$).
   - $1$ grado de traslación libre ($T_z$, a lo largo del eje del perno).
   - $2$ traslaciones restringidas (para empujar y guiar la corredera).
2. Revisando la tabla canónica de uniones cinemáticas (Sección 3.1), la única unión con estas características es la unión **Punto-Línea (*Point-Line*)** ($c_k = 2$, GDL $= 4$).
3. **Modificación de la Restricción en CAD:**
   - Regresar al árbol de ensamble y editar la restricción de coincidencia `Mate:3` entre el brazo verde y el bloque rojo.
   - Originalmente, la restricción vinculaba el eje de simetría cilíndrico del agujero con el eje del perno (Línea con Línea $\implies$ Cilíndrica).
   - Modificar la selección: en lugar del eje del agujero verde, seleccionar su **centro geométrico (Punto central de la arista circular)**, manteniendo como segunda entidad el eje cilíndrico del perno rojo (Línea).
   - Al aceptar, la restricción de ensamble se convierte en un acoplamiento punto-eje.
4. **Verificación en Simulación Dinámica:**
   - Inventor reinterpreta la restricción y conmuta automáticamente la unión a **Punto-Línea 3**.
   - Abrir **Estado del mecanismo**: el indicador confirma **Redundancias: 0**, grados de libertad del ensamble $= 1$.
   - El sistema es ahora matemáticamente determinista. Todas las fuerzas de reacción calculadas son rigurosamente únicas.

> **Consecuencia en el dimensionamiento ingenieril:**
> Al liberar la capacidad del brazo verde de soportar flexotorsión en $R_x$ y $R_y$, el cálculo asume que el bloque deslizante y su guía soportan el $100\%$ de los momentos reactivos. La corredera resultará ligeramente sobredimensionada respecto a un modelo de elasticidad distribuida, lo cual es el criterio conservador y seguro estándar en ingeniería de máquinas.

---

### 4.4. Ejemplo 4: Mecanismo de Leva, Balancín y Válvula (*CAM Assembly*)

#### Contexto y Objetivo
Modelar un tren de accionamiento mecánico de válvula de admisión/escape de motor de combustión interna. El ejercicio requiere crear uniones manuales puras, alinear sistemas coordenados y gestionar contactos con puntos y planos auxiliares de construcción.



![Vista general del ensamble CAM.iam: Eje de leva inferior, varilla empujadora azul, balancín superior gris y válvula verde.](imagenes/CONTROL 1_shared_screen_CAP_21_9750s.jpg)



#### Archivo de Trabajo
- `CAM.iam`.

#### Desarrollo Paso a Paso

##### Paso 1: Inserción de la Unión Cilíndrica en la Válvula Verde
1. Entrar a Simulación Dinámica. El ensamble no tiene uniones creadas.
2. Hacer clic en **Insertar unión $\to$ Cilíndrica**.
3. El vástago de la válvula verde debe trasladarse verticalmente y tener posibilidad de rotar libremente sobre la guía fija.
4. **Problema de alineación de marcos locales:** Al seleccionar la superficie de la guía (bancada) y el vástago verde, sus centros geométricos distan en la vertical. Inventor intentará juntar los orígenes desplazando los sólidos 

![Captura CAP_22](imagenes/CONTROL 1_shared_screen_CAP_22_10000s.jpg)

.
5. **Solución:** Utilizar el plano de construcción (*Work Plane*) auxiliar provisto en el archivo de diseño, ubicado en la intersección geométrica de montaje. Seleccionar la arista circular de referencia de la bancada fija y el plano de construcción del vástago. Alinear los vectores directores $Z$ en sentido paralelo. Al pulsar *Aplicar*, la válvula queda restringida en traslación axial suave sin desarmar el ensamble.



![Inserción de junta de revolución/cilíndrica en el vástago de la válvula verde.](imagenes/CONTROL 1_shared_screen_CAP_22_10000s.jpg)



##### Paso 2: Unión de Revolución en el Balancín
1. Seleccionar **Insertar unión $\to$ Revolución**.
2. Seleccionar la cara cilíndrica del pivote central del balancín y el eje cilíndrico del pasador fijo de la bancada 

![Captura CAP_23](imagenes/CONTROL 1_shared_screen_CAP_23_10300s.jpg)

.
3. Asegurar que las ternas cartesianas compartan el mismo vector normal al eje de giro para que no se produzcan momentos flectores inducidos por desalineación artificial.



![Alineamiento de la unión de revolución en el pivote del balancín horizontal.](imagenes/CONTROL 1_shared_screen_CAP_23_10300s.jpg)



##### Paso 3: Contacto Esfera-Plano entre Balancín y Cabeza de Válvula
1. El balancín interactúa con la cabeza de la válvula verde a través de una protuberancia esférica de contacto.
2. **Error común de diseño:** Seleccionar la junta como *Esférica*. Un par esférico restringe todas las traslaciones ($T_x = T_y = T_z = 0$), lo que provocaría que al girar el balancín, este arranque a la fuerza la válvula de su guía vertical, bloqueando el mecanismo.
3. **Selección correcta:** La interacción física real es la de una superficie esférica apoyada y deslizante tangencialmente sobre un plano. Corresponde a una unión **Punto-Plano (*Point-Plane*)** ($1$ restricción normal, $5$ GDL libres: $2$ traslaciones sobre el plano y $3$ rotaciones).
4. Procedimiento de inserción:
   - En el cuadro de diálogo de unión, seleccionar **Punto-Plano** 

![Captura CAP_24](imagenes/CONTROL 1_shared_screen_CAP_24_10800s.jpg)

.
   - **Componente 1 (Plano):** Seleccionar la cara plana circular superior de la cabeza de la válvula verde 

![Captura CAP_25](imagenes/CONTROL 1_shared_screen_CAP_25_10850s.jpg)

.
   - **Componente 2 (Punto):** Como los sólidos esféricos continuos en CAD no poseen vértices seleccionables por defecto, seleccionar el punto de construcción auxiliar (*Work Point 1*) ubicado en el centro o polo tangencial de la esfera del balancín 

![Captura CAP_26](imagenes/CONTROL 1_shared_screen_CAP_26_10875s.jpg)

.
   - Verificar la coincidencia de normales y hacer clic en *Aplicar* 

![Captura CAP_27](imagenes/CONTROL 1_shared_screen_CAP_27_10900s.jpg)

.



![Selección de la junta Punto-Plano para modelar el contacto esférico sobre la cabeza de la válvula.](imagenes/CONTROL 1_shared_screen_CAP_24_10800s.jpg)





![Selección de la cara plana de la válvula como Componente 1 en la unión Punto-Plano.](imagenes/CONTROL 1_shared_screen_CAP_25_10850s.jpg)





![Selección del punto de trabajo de la esfera del balancín como Componente 2 en el árbol de modelado.](imagenes/CONTROL 1_shared_screen_CAP_26_10875s.jpg)





![Verificación de vectores normales alineados entre la cara de la válvula y la terna del balancín.](imagenes/CONTROL 1_shared_screen_CAP_27_10900s.jpg)



##### Paso 4: Cierre Cinemático en la Varilla de Empuje (*Pushrod*)
1. Repetir el procedimiento en el extremo opuesto del mecanismo:
   - Unir la varilla empujadora azul con su guía mediante unión **Cilíndrica** 

![Captura CAP_29](imagenes/CONTROL 1_shared_screen_CAP_29_10975s.jpg)

.
   - Acoplar la punta esférica superior de la varilla empujadora con el asiento plano del balancín mediante una unión **Punto-Plano** 

![Captura CAP_28](imagenes/CONTROL 1_shared_screen_CAP_28_10950s.jpg)

.
2. **Prueba Cinemática Dinámica:** Al desplazar verticalmente la varilla azul, el balancín pivota con exactitud angular alrededor de su eje de revolución e induce el descenso de la válvula verde 

![Captura CAP_30](imagenes/CONTROL 1_shared_screen_CAP_30_11100s.jpg)

, reproduciendo el ciclo de distribución de un motor térmico.



![Configuración de la segunda unión Punto-Plano en el contacto entre varilla empujadora azul y balancín.](imagenes/CONTROL 1_shared_screen_CAP_28_10950s.jpg)





![Configuración del par cilíndrico en la guía de la varilla de empuje vertical.](imagenes/CONTROL 1_shared_screen_CAP_29_10975s.jpg)





![Mecanismo CAM completamente ensamblado y operativo sin redundancias en Simulación Dinámica.](imagenes/CONTROL 1_shared_screen_CAP_30_11100s.jpg)



---

### 4.5. [Ejemplo aplicado basado en clase]: Cálculo Numérico Manual de Aceleración y Torque Inercial Requerido

Para ilustrar de forma cuantitativa cómo se interpretan los resultados numéricos arrojados por el solucionador dinámico frente a los cálculos teóricos del ingeniero, se resuelve a continuación un problema de dimensionamiento del actuador de la manivela.

#### Contexto y Objetivo
Calcular el perfil de torque $\tau(t)$ que debe suministrar un servomotor acoplado al eje de una manivela motriz de masa $m$ y longitud $L$ para vencer la inercia rotacional durante un perfil de arranque lineal de velocidad angular desde el reposo hasta una velocidad crucero $\omega_{\text{max}}$, verificando el error que cometería un dimensionamiento estático tradicional.

#### Datos del Sistema y Origen

| Parámetro | Símbolo | Valor numérico | Unidades | Origen / Justificación |
| :--- | :---: | :---: | :---: | :--- |
| Masa de la manivela | $m$ | $1.20$ | $\text{kg}$ | Obtenido de propiedades físicas del material en CAD. |
| Longitud de la manivela | $L$ | $0.25$ | $\text{m}$ | Geometría entre centros de giro del eslabón. |
| Velocidad angular final | $\omega_{\text{max}}$ | $20.0$ | $\text{rad/s}$ | Especificación operativa ($\approx 191\,\text{RPM}$). |
| Tiempo de aceleración transitoria | $\Delta t$ | $0.10$ | $\text{s}$ | Rampa de arranque impuesta en el controlador. |
| Torque de fricción viscosa constante | $\tau_f$ | $0.45$ | $\text{N}\cdot\text{m}$ | Pérdidas por rozamiento en rodamientos. |

#### Estrategia
1. Determinar el momento de inercia másico del eslabón respecto al centro de rotación fijo mediante el Teorema de Steiner (ejes paralelos).
2. Calcular la aceleración angular constante impuesta $\alpha$.
3. Aplicar la ecuación de Euler $\tau_{\text{motriz}} - \tau_f = I_O \alpha$ durante el transitorio ($0 \le t \le \Delta t$).
4. Comparar el torque pico transitorio frente al torque en estado estable ($t > \Delta t$) donde $\alpha = 0$.

#### Resolución Paso a Paso

##### Paso 1: Cálculo del momento de inercia rotacional respecto al punto de giro $O$
Asumiendo la manivela como una barra delgada homogénea de sección transversal uniforme que pivota en uno de sus extremos:

$$I_O = \frac{1}{3} m L^2$$

Sustituyendo los valores numéricos:

$$I_O = \frac{1}{3} (1.20\,\text{kg}) (0.25\,\text{m})^2 = \frac{1}{3} (1.20) (0.0625) = 0.025\,\text{kg}\cdot\text{m}^2$$

##### Paso 2: Determinación de la aceleración angular en el régimen transitorio
Dado que la rampa de aceleración es lineal en el intervalo $[0, 0.10\,\text{s}]$:

$$\alpha = \frac{\Delta \omega}{\Delta t} = \frac{\omega_{\text{max}} - 0}{\Delta t}$$

$$\alpha = \frac{20.0\,\text{rad/s} - 0\,\text{rad/s}}{0.10\,\text{s}} = 200.0\,\text{rad/s}^2$$

##### Paso 3: Determinación del torque motriz pico transitorio ($0 \le t \le 0.10\,\text{s}$)
Aplicando la sumatoria de torques en el eje $O$:

$$\sum \tau_O = I_O \alpha \Longrightarrow \tau_{\text{motriz}} - \tau_f = I_O \alpha$$

Despejando el torque que debe entregar el motor:

$$\tau_{\text{motriz, pico}} = I_O \alpha + \tau_f$$

Sustituyendo los términos:

$$\tau_{\text{motriz, pico}} = (0.025\,\text{kg}\cdot\text{m}^2)(200.0\,\text{rad/s}^2) + 0.45\,\text{N}\cdot\text{m}$$

$$\tau_{\text{motriz, pico}} = 5.00\,\text{N}\cdot\text{m} + 0.45\,\text{N}\cdot\text{m} = 5.45\,\text{N}\cdot\text{m}$$

##### Paso 4: Determinación del torque motriz en régimen permanente estacionario ($t > 0.10\,\text{s}$)
Una vez alcanzada la velocidad constante $\omega = 20.0\,\text{rad/s}$, la aceleración angular se anula:

$$\alpha = 0 \implies \tau_{\text{motriz, estable}} = \tau_f = 0.45\,\text{N}\cdot\text{m}$$

#### Interpretación Física e Ingenieril
El torque pico que experimenta el actuador durante los primeros $100\,\text{ms}$ es:

$$\frac{\tau_{\text{motriz, pico}}}{\tau_{\text{motriz, estable}}} = \frac{5.45\,\text{N}\cdot\text{m}}{0.45\,\text{N}\cdot\text{m}} \approx 12.11$$

Un cálculo estático tradicional dimensionaría el motor para entregar $0.45\,\text{N}\cdot\text{m}$. En la práctica, dicho motor se bloquearía por saturación de corriente o dispararía las protecciones por sobrecarga en el instante de encendido. La simulación dinámica en Inventor reproduce exactamente esta curva en el *Output Grapher*, permitiendo seleccionar un motor con capacidad de sobretorque transitorio de al menos $5.45\,\text{N}\cdot\text{m}$.

---

## 5. Puntos Críticos del Profesor, Errores Comunes y Tips de Examen/Laboratorio

> **1. Confundir Fuerzas con Esfuerzos:**
> - En **Simulación Dinámica (*Dynamic Simulation*)** únicamente se calculan parámetros cinemáticos y cinéticos: posiciones, velocidades, aceleraciones, momentos y **fuerzas de reacción** $[\text{N}]$. No calcula esfuerzos mecánicos ni deformaciones.
> - Para saber si el componente se fractura o deforma plásticamente, se deben exportar las cargas en el instante crítico al entorno de **Análisis de Esfuerzos (*Stress Analysis / FEA*)** para obtener los esfuerzos de Von Mises $[\text{MPa}]$ y factores de seguridad.

> **2. Limitación de Extracción de Datos a Uniones Cinemáticas:**
> - El solucionador dinámico **solo puede registrar y graficar fuerzas y velocidades en las uniones cinemáticas creadas**.
> - Si se requiere medir la aceleración o fuerza en un punto geométrico intermedio o extremo de un eslabón (donde no hay acoplamiento), el software no entregará datos directamente en ese punto a menos que se inserte una unión artificial o una traza cinemática (*Trace*).

> **3. El Peligro de Ignorar el Mensaje de Sobre-restricción:**
> - Si Inventor advierte que el mecanismo tiene grados de libertad redundantes, **la simulación se ejecuta pero los valores de fuerza de reacción arrojados son espurios o no deterministas** (corresponden a una sola solución elegida arbitrariamente por el algoritmo entre infinitas combinaciones matemáticamente válidas).
> - En evaluaciones o sustentaciones de proyectos, entregar cálculos de esfuerzo con fuerzas extraídas de uniones redundantes invalida el diseño. Siempre se debe verificar en **Estado del mecanismo (*Mechanism Status*)** que la redundancia sea nula ($0$).

> **4. Modelado de Elementos Flexibles (Hilos, Cuerdas y Cables):**
> - Las piezas en Inventor Simulation se computan formalmente como **sólidos rígidos continuos**. Si se modela un cable como una varilla sólida y la cinemática del sistema produce una inversión de esfuerzo que la somete a compresión, el software no mostrará el pandeo o arrugamiento real de la cuerda; continuará empujando rígidamente como si fuera una barra de acero.
> - Es deber del diseñador validar en el *Output Grapher* que la fuerza axial interna en uniones que modelan cables sea siempre positiva (tracción pura: $F_{\text{axial}} > 0$).

---

## Checklist Rápido de Verificación para Laboratorio

- [ ] ¿Están todas las piezas con densidad y masa asignada antes de ingresar a simulación dinámica?
- [ ] ¿Se fijó a tierra (*Grounded*) la bancada principal o chasis del mecanismo?
- [ ] ¿Está orientada correctamente la gravedad ($\vec{g}$) en el nodo de *Cargas externas* respecto a los ejes de la máquina?
- [ ] ¿Se verificó en **Estado del mecanismo** que el conteo de redundancias sea estrictamente cero ($0$)?
- [ ] ¿Las ternas de coordenadas locales ($X, Y, Z$) de los pares cinemáticos insertados manualmente tienen los ejes directores y normales apuntando en el mismo sentido antes de pulsar *Aplicar*?
- [ ] ¿Se inspeccionó visualmente el movimiento antes de graficar fuerzas para asegurar que los eslabones no atraviesen topes o paredes físicas?