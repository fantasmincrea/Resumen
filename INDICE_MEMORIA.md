# Índice Maestro de Estudios (Memoria de Cursos)

Carpeta raíz en Google Drive: `1Ll8Rh9_0JdO-4kIUdaQSnqxLayJWRFFv`

---

## IC3 — Ingeniería de Control 3 (`1AMC0033`) — COMPLETADO (21/21 videos)
- **Drive Folder ID:** `1DJdd-nAJxXusq4DOYhf7omW73IC6aOqQ`
- **Docente:** Mg. Ing. Carlos Hernán Inga Espinoza
- **Evaluación:** $NF = 0.10\,LB1 + 0.25\,TP1 + 0.20\,PC1 + 0.10\,LB2 + 0.35\,TF1$
- **Guía Maestra Comparativa:** `IC3/IC3_00_Guia_Maestra_Controladores_y_Estimadores.pdf` (cuándo usar P, PID, RP, RP-AI, LQR, LQI, LMQR/LMQI, Feedback+Feedforward, LQR/LQI discreto, Observador Optimal, Filtro de Kalman y Fusión de Sensores fija/dinámica).

### Clases procesadas (20 PDFs de clase + 1 Guía Maestra; todos con código MATLAB adjunto donde aplica)
1. **Semana 01 Parte 1 (`IC3_1.1`):** `IC3_Semana01_Parte1_Silabo_y_Presentacion.pdf` — Sílabo (4 unidades), evaluación, entregas y reglas.
2. **Semana 01 Parte 2 (`IC3_1.2`):** `IC3_Semana01_Parte2_Control_Digital_y_Ecuaciones_en_Diferencias.pdf` (+ `s1_e1.m`, `s1_e2.m`) — Destilación atmosférica, HART/Fieldbus/ISA100, sensor/transductor/transmisor, lazo discreto (ADC/DAC), causalidad y ecuaciones en diferencias.
3. **Semana 02 Parte 1 (`IC3_2.1`):** `IC3_Semana02_Parte1_Transformada_Z_y_Muestreo.pdf` — Transformada Z, convergencia, señales de prueba, Euler/coseno y Timer Interrupts vs `delay()`.
4. **Semana 02 Parte 2 (`IC3_2.2`):** `IC3_Semana02_Parte2_Transformada_Inversa_Z_y_Laplace.pdf` — Propiedades Z, TVI/TVF, Transformada Inversa Z (fracciones parciales y polos complejos) y $z = e^{sT}$.
5. **Semana 03 Parte 1 (`IC3_3.1`):** `IC3_Semana03_Parte1_Tiempo_de_Muestreo_y_Discretizacion.pdf` — ZOH, $T_{\text{proc}} < T_s \le T_d$, criterios de $T_d$ (1.er, 2.º y orden superior, espacio de estados) y Euler en retroceso.
6. **Semana 03 Parte 2 (`IC3_3.2`):** `IC3_Semana03_Parte2_ZOH_y_Reduccion_Sistemas_Discretos.pdf` (+ `s3_e1.m`, `s3_e2.m`) — Euler 2.º orden, ZOH vs FOH, `c2d`, reducción de bloques discretos en serie y lazo cerrado (`feedback`).
7. **Semana 04 Parte 1 (`IC3_4.1`):** `IC3_Semana04_Parte1_Estabilidad_Jury_e_Identificacion.pdf` (+ `s4_e1.m`, `s4_e2.m`) — Estabilidad plano $s$ vs $z$, Criterio de Jury, franja primaria/complementaria e Identificación (`ident`/`tfest`, Fit Index $>90\%$).
8. **Semana 04 Parte 2 (`IC3_4.2`):** `IC3_Semana04_Parte2_Identificacion_Ruido_y_Filtro_Pasa_Bajos.pdf` — Guía LB1, señal multinivel con ruido, derivación e implementación de Filtro Pasa Bajos (LPF) discreto y efecto de $\omega_c$ y $T$ en Fit Index.
9. **Semana 05 Parte 2 (`IC3_5.2`):** `IC3_Semana05_Parte2_Error_Estado_Estacionario_Discreto.pdf` (+ `s5_e1.m`) — Lineamientos LB1/TP1, TVF en $z$, derivación de $E(z)$ en lazo cerrado, ganancia $K$ con ZOH y Simulink (`s5e3.slx`).
10. **Semana 09 Parte 1 (`IC3_9.1`):** `IC3_Semana09_Parte1_Espacio_de_Estados_Discreto_y_Muestreo.pdf` (+ `s9_e1.m`, `s9e2 (2).m`) — Espacio de estados con perturbaciones y ruido, solución exacta ZOH ($A_k = e^{AT}$), $T_{\text{ident}}$ vs $T_{\text{control}}$ y motor DC.
11. **Semana 09 Parte 2 (`IC3_9.2`):** `IC3_Semana09_Parte2_Control_Optimo_LQR_LQI_Riccati.pdf` (+ `s9e1 (2).m`) — Optimización convexa, Lagrangiano, Hamiltoniano, KKT, DRE/ARE (`are`), LQR, LQI y comparativa RP/RP-AI/LQR/LQI con y sin fricción seca.
12. **Semana 10 Parte 1 (`IC3_10.1`):** `IC3_Semana10_Parte1_Control_Optimo_Costo_Mixto_LMQR.pdf` (+ `s10e1.m`) — Función de costo mixta ($x^T N u$), Riccati modificada, optimización de potencia ($i\cdot V$) y energía ($\text{Wh}$) en motor DC, extensión LMQI.
13. **Semana 10 Parte 2 (`IC3_10.2`):** `IC3_Semana10_Parte2_Control_Optimo_Feedback_Feedforward.pdf` (+ `fbff_tornillosinfin.m`) — Seguimiento de modelo de referencia, sistema ampliado, Riccati ($P_{11}$) + Lyapunov (`lyap` para $P_{12}$), $K_{fb}$/$K_{ff}$ y límites numéricos de $q$.
14. **Semana 11 Parte 1 (`IC3_11.1`):** `IC3_Semana11_Parte1_Observador_Optimal.pdf` (+ `s11e1.m`) — Lineamientos LB2, derivación del Observador Optimal vía Riccati ($R = I_n$, $P = SC^T(CC^T)^{-1}$, $K_e = R^{-1}P$) e instrumentación mínima.
15. **Semana 11 Parte 2 (`IC3_11.2`):** `IC3_Semana11_Parte2_Control_Optimo_Discreto_LQR_LQI.pdf` (+ `s11e2.m`) — Hamiltoniano discreto, DARE (`idare`), sensibilidad a $\Delta t$ (continuo vs discreto) y LQI discreto ($u = -K_{1:2}x - K_3 a_e$).
16. **Semana 12 Parte 1 (`IC3_12.1`):** `IC3_Semana12_Parte1_Identificacion_Minimos_Cuadrados.pdf` (+ `minimoscuadrados.m`) — Identificación en espacio de estados discreto ($\hat{\theta} = (D^T D)^{-1} D^T Y$, $b_1 = 0$), validación cruzada y *Fit Index* multivariable con norma de Frobenius.
17. **Semana 12 Parte 2 (`IC3_12.2`):** `IC3_Semana12_Parte2_Filtro_de_Kalman.pdf` (+ `kallmansinfin1 (1).m`) — Modelo estocástico, ruido blanco vs gris, covarianzas $Q/R$, matriz de información, derivación del Filtro de Kalman discreto y comparativa vs Observador Optimal.
18. **Semana 13 Parte 1 (`IC3_13.1`):** `IC3_Semana13_Parte1_Asesoria_LB2_Extension_Posicion_y_PI.pdf` — Asesoría LB2, extensión analítica velocidad→posición (continuo `[0 1 0]` vs discreto `[1 dt 0]`), observabilidad e indicadores IAE/ITAE/ISE/ITSE.
19. **Semana 13 Parte 2 (`IC3_13.2`):** `IC3_Semana13_Parte2_Fusion_de_Sensores_Kalman_Tolerante_a_Fallas.pdf` (+ `fusiondesensores.m`) — Fusión de sensores con Kalman continuo (CARE / `icare`), ruido gris y ganancia dinámica tolerante a fallas (desconexión y *offset* con $R_{ii} = 10^{10}$).
20. **Semana 14 Parte 1 (`IC3_14.1`):** *(Sin contenido lectivo grabado — sesión de evaluación en salas pequeñas en silencio).*
21. **Semana 14 Parte 2 (`IC3_14.2`):** `IC3_Semana14_Parte2_Lineamientos_Trabajo_Final.pdf` — Guía completa del Trabajo Final (control óptimo + Kalman 1 sensor + fusión $\ge 3$ sensores en bandeja/tornillo sin fin con carga variable).

---

## Otros cursos en Google Drive (carpetas creadas, pendientes de procesar)
- `BIOINGENIERIA` (`1AD5PoGPiuQfHbo978HkVeXNlOB9clGrZ`)
- `CONTROL 1` (`1KdtSxIsODGU5BEjxDO8U0DTAlhHs8Fz6`)
- `CPI` (`1SsCYO7R_A8pAGJTFN4bzE67LheAkZF65`)
- `DSM` (`1BLSY19L7UM1vf1gZk1C0bdfT_h3EYi20`)
- `EI` (`1JncN6BqGY1wBHWt0rhGoUlv1cH9d0w1P`)
- `MANUFACTURA Y CIENCIA DE MATERIALES` (`1yYkC6VexVpcRWhC0iwYti1Qb6Gf6AfpT`)
- `MATEMATICA APLICADA A LA ROBOTICA` (`1ZxR74mMbjHxM5aCNOxaUZrJwz76O52j-`)
- `MDS` (`1lPfC1Gf63zQms_pl7r3DtSXd2CH-jb8y`)
- `MECANICA PARA INGENIEROS` (`109WffjkhWsz8wXH0xbud_r3s6Ugxh8dV`)
- `PDI` (`1sAB8CPn4HrpBctYVy58Z1r8n6jsLo6oP`)
- `PI` (`1o__bynpoofHIMze6rNpvAHclIrIaUaW1`)
- `PROGRAMACION DE COMPUTADORAS` (`1BtsC2YC7xnUhwc0QkNT5Ws5kJamZN5Ey`)
- `RESISTENCIA DE MATERIALES` (`1QEUgX-fHBI79KWpeLa5L9Aqy94-xNBJC`)
- `SENSORES Y ACTUADORES` (`1XVRx3s6nLB4tcC3WbhlIOFRnYhRkgJ6P`)
- `SENALES Y SISTEMAS` (`1SPyEbnuYcK8-IS26f6qFmJTjk1QF3UC3`)


---

## Curso 2: RESISTENCIA DE MATERIALES (COMPLETADO — 26/27 videos + Guía Maestra; `SEM2.1.mp4` corrupto en Drive)

- **Guía Maestra:** `RESISTENCIA DE MATERIALES\RM_00_Guia_Maestra_Resistencia_de_Materiales.pdf`
- **S01 P1:** `RM_Semana01_Parte1_Equilibrio_Cargas_DCL_Organizacion.pdf` — Equilibrio estático, cargas, apoyos 2D, DCL, viga con cable, organización ANSYS.
- **S01 P2:** `RM_Semana01_Parte2_Armaduras_Sistemas_Equivalentes_Metodo_Nudos.pdf` — Armaduras planas, sistemas fuerza-par equivalentes, Método de los Nudos vs. Secciones.
- **S02 P1:** *(CORRUPTO EN DRIVE: `SEM2.1.mp4` sin `moov atom`, no decodificable)*.
- **S02 P2:** `RM_Semana02_Parte2_Centroides_Armaduras_Vigas.pdf` — Centroides, armaduras y vigas.
- **S03 P1:** `RM_Semana03_Parte1_Esfuerzos_Axial_Cortante_Aplastamiento_Hooke_Poisson.pdf` — Esfuerzo normal, cortante simple/doble, aplastamiento, plano 45°, ensayo tracción, Hooke 1D/3D, Poisson, $G$.
- **S04 P1:** `RM_Semana04_Parte1_Deformacion_Axial_Termica_Hiperestaticos_Concentracion_Esfuerzos.pdf` — Deformación axial (PELEA), térmica, hiperestáticos por superposición, Saint-Venant, factor $K$, barra rígida.
- **S04 P2:** `RM_Semana04_Parte2_Lab1_Carga_Axial_ANSYS.pdf` — Lab 1 ANSYS Workbench (`Line Bodies`, `BEAMDIRECT`, validación barra escalonada).
- **S05 P1:** `RM_Semana05_Parte1_Torsion_Ejes_Engranajes_DMT_Concentracion_Esfuerzos.pdf` — Torsión elástica, $J$, ángulo $\phi$, hiperestáticos, engranajes rectos, DMT, concentración $K$, motores.
- **S05 P2:** `RM_Semana05_Parte2_Torsion_Engranajes_y_Diseno_de_Ejes.pdf` — Ejes escalonados (DMT), transmisión por engranajes con verificación de falla, diseño por resistencia y rigidez.
- **S06 P1:** `RM_Semana06_Parte1_Flexion_Pura_Momento_Inercia_Steiner_Cargas_Combinadas.pdf` — Flexión pura (Navier), curvatura $EI$, perfiles AISC W, Teorema de Steiner, cargas combinadas excéntricas.
- **S06 P2:** `RM_Semana06_Parte2_Lab2_Flexion_Vigas_ANSYS.pdf` — Lab 2 ANSYS vigas W12x40 (`Line Bodies`, `Path`, diagramas V-M, `Beam Section Results`, `SX`, $FS_Y$).
- **S07 P1:** `RM_Semana07_Parte1_Flexion_Compuesta_Concentracion_Esfuerzos_Carga_Excentrica.pdf` — Prismas compuestos (sección transformada, concreto armado), concentración en flexión, carga axial excéntrica.
- **S07 P2:** `RM_Semana07_Parte2_Armaduras_Esfuerzo_Deformacion_ANSYS_Trabajo_Parcial.pdf` — Armaduras (`Link/Truss` vs `Beam`), miembro crítico y pautas del Trabajo Parcial.
- **S09 P1:** `RM_Semana09_Parte1_Transformacion_Esfuerzos_Circulo_de_Mohr.pdf` — Transformación de esfuerzos 2D/3D, Círculo de Mohr, esfuerzos principales y cortante máximo.
- **S09 P2:** `RM_Semana09_Parte2_Circulo_Mohr_3D_Cortante_Absoluto_Cargas_Combinadas.pdf` — Círculos de Mohr 3D, cortante máximo absoluto, carga combinada flexión+torsión.
- **S10 P1:** `RM_Semana10_Parte1_Criterios_Falla_Tresca_VonMises_Mohr.pdf` — Criterios de falla estática: Tresca, von Mises (dúctiles) y Mohr (frágiles).
- **S10 P2:** `RM_Semana10_Parte2_Recipientes_Presion_Pared_Delgada_Deformaciones_Planas.pdf` — Recipientes a presión de pared delgada (cilíndricos/esféricos, ASME VIII) y transformación de deformaciones planas.
- **S11 P1:** `RM_Semana11_Parte1_Deflexion_Vigas_Integracion_Macaulay_Superposicion.pdf` — Deflexión de vigas: integración directa, funciones de singularidad (Macaulay), superposición y tablas.
- **S11 P2:** `RM_Semana11_Parte2_Torsion_Ejes_Huecos_Escalonados_Lab3_ANSYS.pdf` — Ejes circulares huecos/escalonados y lineamientos Lab 3 ANSYS.
- **S12 P1:** `RM_Semana12_Parte1_Pandeo_Columnas_Euler_Secante_AISC_ASD.pdf` — Pandeo de columnas: Euler, longitud efectiva, esbeltez, fórmula de la secante y diseño AISC-ASD.
- **S12 P2:** `RM_Semana12_Parte2_Pandeo_Euler_Secciones_Compuestas_Steiner_Puntales.pdf` — Pandeo en secciones compuestas (Steiner, eje débil) y diseño de puntales.
- **S13 P1:** `RM_Semana13_Parte1_Fundamentos_FEM_FEA_Energia_Potencial_ANSYS_APDL.pdf` — Fundamentos CAE/FEM/FEA, energía potencial mínima, matriz de rigidez 1D y ANSYS APDL.
- **S13 P2:** `RM_Semana13_Parte2_ANSYS_APDL_Lab3_Euler_Timoshenko_Pandeo.pdf` — Validación APDL 1D, Euler-Bernoulli vs. Timoshenko, `SHELL181` y pandeo elástico.
- **S14 P1:** `RM_Semana14_Parte1_ANSYS_Mallado_Contactos_Postprocesamiento_Multizone.pdf` — Mallado ANSYS, métricas de calidad, contactos (`Bonded`/`No Separation`), `Multizone` y `Stress Tool`.
- **S14 P2:** `RM_Semana14_Parte2_FEA_NoLineal_Fatiga_Lab4_Engranajes_Rectos.pdf` — FEA no lineal y fatiga (caso Liebherr), Lab 4 y dimensionamiento básico de engranajes rectos.
- **S15 P1:** `RM_Semana15_Parte1_ANSYS_Static3D_PlaneStress2D_Viga_Hiperestatica.pdf` — ANSYS Static 3D (`Frictionless Supports`), 2D `Plane Stress` (piñón-cremallera) y viga hiperestática.
- **S15 P2:** `RM_Semana15_Parte2_Pandeo_Lineal_ANSYS_Euler_Normas_AGMA.pdf` — Pandeo lineal (`Eigenvalue Buckling`) en ANSYS, normas AGMA 2001-D04 y ética CIP.


---

## Curso 3: CONTROL 1 (COMPLETADO Y MEJORADO — 3/3 videos)

- **S02:** `C1_Semana02_Laplace_EDOs_CircuitoRC_Discretizacion_Euler_MATLAB.pdf` — Transformada de Laplace, fracciones parciales, circuito RC, discretización de Euler en retroceso, solvers `ode23`/`ode45`/`ode89` en MATLAB.
- **S04:** `C1_Semana04_Modelamiento_MotorDC_Linealizacion_Tanque_MATLAB.pdf` — Modelamiento electromecánico (motor DC + piñón-cremallera), puntos de equilibrio, linealización jacobiana, tanque hidráulico no lineal vs. `lsim` en MATLAB.
- **S10:** `C1_Semana10_Controladores_PID_Asignacion_Polos_Prefiltro_MATLAB.pdf` — Controladores P/PI/PID por asignación de polos, polos no dominantes, prefiltro $F(s)$/$P_f(s)$ y simulación comparativa en MATLAB.


---

## Curso 4: BIOINGENIERIA (COMPLETADO Y MEJORADO — 4/4 videos)

- **01:** `BIO_01_Biologia_Molecular_ADN_ARN_Dogma_Central_Proteinas.pdf` — Procariotas vs. eucariotas, ATP, ADN/ARN, Dogma Central (replicación, transcripción, traducción), código genético y proteínas.
- **02:** `BIO_02_Exposiciones_Trabajo_Parcial_Proyectos_Bioingenieria.pdf` — Exposiciones del Trabajo Parcial (calidad de agua, bioplásticos, UV-C/electrocloración, espectroscopía NIR malaria, mitigación de heladas) y retroalimentación.
- **03:** `BIO_03_Tabla_Decisiones_Celdas_Combustible_Microbianas_MFC.pdf` — Tabla de decisiones ponderada, Celdas de Combustible Microbianas (MFC), respiración celular, reacciones redox y variantes (MEC, MDC).
- **04:** `BIO_04_Sistema_Cardiovascular_ECG_Electrofisiologia_Sistema_Nervioso_EEG.pdf` — Sistema cardiovascular, hemodinámica, electrofisiología cardíaca (ECG P-QRS-T, marcapasos, desfibrilador, oximetría) y sistema nervioso (potencial de acción, EEG).


---

## Curso 5: CPI (Control de Procesos Industriales) (COMPLETADO Y MEJORADO — 10/10 videos)

- **S01:** `CPI_Semana01_Automatizacion_ISA95_PLC_DCS_4a20mA_TIA_Portal.pdf` — Automatización (CAPEX/OPEX), Pirámide ISA-95, PLC vs. DCS, 4–20 mA, PID paralelo y SCL en TIA Portal.
- **S02:** `CPI_Semana02_Normativa_ISA51_PID_Calibracion_Python_PLC.pdf` — Normativa ANSI/ISA-5.1/5.3, tagging P&ID, bloques I/P y raíz cuadrada, calibración en Python, borneras PLC.
- **S04:** `CPI_Semana04_Arquitecturas_Control_Cascada_Interlocks_SCL.pdf` — Arquitecturas de control, Filosofía de Control (PV/MV, Interlocks), Control en Cascada (criterio 3:1) y SCL S7-1500.
- **S09:** `CPI_Semana09_Estrategias_Operaciones_Unitarias_NORMX_SCALEX_SCL.pdf` — Estrategia vs. método, operaciones de transferencia de masa, `NORM_X`/`SCALE_X` y FSM en SCL.
- **S10:** `CPI_Semana10_Operaciones_Unitarias_Control_Multivariable_TIA_Portal.pdf` — Operaciones unitarias, control multivariable P&ID (Feedforward+Feedback, Cascada, Ratio, Split Range, Override) y TIA Portal.
- **S11:** `CPI_Semana11_Sintonizacion_PID_Ziegler_Nichols_Dahlin_PID_Compact.pdf` — Sintonización empírica (Ziegler-Nichols LA/LC, Dahlin) y `PID_Compact` en TIA Portal (OB30).
- **S12:** `CPI_Semana12_Arquitectura_Modular_TIA_Portal_Cascada_Ratio_Override.pdf` — Arquitectura modular PLC (OB1, DI/AI/AO), PI caudal, cascada Nivel-Caudal, Ratio, Override MIN y rango partido.
- **S13:** `CPI_Semana13_PID_Compact_ModeActivate_Feedforward_SplitRange_SCL.pdf` — `PID_Compact`, sintonización sin colisiones, `ModeActivate`, Cascada, Ratio, Feedforward y Split Range en SCL/Ladder.
- **S14:** `CPI_Semana14_Control_Avanzado_Cascada_Ratio_Override_Feedforward_Python.pdf` — Control avanzado (Cascada, Ratio, Override Anti-Windup, Split-Range, Feedforward), balances y simulación en Python.
- **S15:** `CPI_Semana15_Control_Multivariable_SIS_IEC61511_SIMC_Python.pdf` — Control multivariable (SIMC, Ratio Trim, Override MIN/MAX), SIS / IEC 61511, FOPDT en Python y 10 casos industriales.


---

## Curso 6: DSM (Diseño de Sistemas Mecánicos) (COMPLETADO Y MEJORADO — 11/11 videos)

- **S01:** `DSM_Semana01_Arquitectura_CicloVida_VDI2221_VDI2206_Matriz_Multicriterio.pdf`
- **S02:** `DSM_Semana02_VDI2221_Requerimientos_Modelado_Funcional_Morfologia.pdf`
- **S03:** `DSM_Semana03_Matriz_Morfologica_Sintesis_Cinematica_VDI2225_MATLAB.pdf`
- **S04:** `DSM_Semana04_Arquitectura_Funcional_TRIZ_Matriz_Morfologica_VDI2225.pdf`
- **S06:** `DSM_Semana06_Diseno_Preliminar_Definitivo_Arquitectura_Modular_Pahl_Beitz.pdf`
- **S09:** `DSM_Semana09_Tolerancias_ASME_ISO_DFX_Seleccion_Materiales_Ashby.pdf`
- **S10:** `DSM_Semana10_DFX_Seleccion_Procesos_Manufactura_DFMA_Boothroyd.pdf`
- **S11:** `DSM_Semana11_Simulacion_Dinamica_Inventor.pdf`
- **S12:** `DSM_Semana12_Simulacion_Dinamica_Inventor.pdf`
- **S13:** `DSM_Semana13_Simulacion_Esfuerzos_FEA_y_Modal.pdf`
- **S15:** `DSM_Semana15_Diseno_Detalles_Confiabilidad_Ullman_FMEA_Costos.pdf`


---

## Curso 7: MANUFACTURA Y CIENCIA DE MATERIALES (COMPLETADO — 18/18 videos)

- **S01:** `MCM_Semana01_Materiales_Ingenieria_y_Aleaciones.pdf`
- **S02:** `MCM_Semana02_Tratamientos_Termicos_CCT_Dureza.pdf`
- **S03:** `MCM_Semana03_Diagramas_de_Fases_y_Equilibrio.pdf`
- **S04:** `MCM_Semana04_Diagrama_Fe_C_y_Regla_de_la_Palanca.pdf`
- **S05:** `MCM_Semana05_Ensayo_Traccion_Propiedades_Mecanicas.pdf`
- **S05 Lab:** `MCM_Semana05_Lab_Procesos_de_Forja.pdf`
- **S06:** `MCM_Semana06_PracticaCalificada1.pdf`
- **S07:** `MCM_Semana07_Fundicion_de_Metales_y_Mazarotas.pdf`
- **S08:** `MCM_Semana08_Fundicion_Diseno_Mazarotas.pdf`
- **S09:** `MCM_Semana09_Soldadura_SMAW.pdf`
- **S10:** `MCM_Semana10_Costos_Soldadura_SMAW_y_Planos.pdf`
- **S11:** `MCM_Semana11_Mecanizado_y_Torno.pdf`
- **S11 Lab:** `MCM_Semana11_Lab_Mecanizado_y_Torneado.pdf`
- **S12:** `MCM_Semana12_Torneado_Parametros_Mecanizado.pdf`
- **S13:** `MCM_Semana13_Conformacion_Mecanica_Laminas.pdf`
- **S14:** `MCM_Semana14_PC2_Soldadura_Torno_Embutido.pdf`
- **S15:** `MCM_Semana15_Asesoria_Proyecto_Final_y_Procesos.pdf`
- **S16:** `MCM_Semana16_Sustentacion_Proyectos_Manufactura.pdf`


## 8. EI — Electrónica Industrial (19/19 PDFs)
- **Carpeta:** `C:\Users\Lenovo\Documents\RESUMENES\EI`
- **Estado:** 100% completado (19 clases procesadas, sin diagramas ASCII, con código ST/Ladder, ecuaciones KaTeX e imágenes).
- **PDFs generados:**
  1. `EI_Semana01_Parte2_Modbus_FactoryIO_CODESYS.pdf`
  2. `EI_Semana02_Parte1_Sensores_Senales_e_IP.pdf`
  3. `EI_Semana02_Parte2_FactoryIO_CODESYS_ModbusTCP.pdf`
  4. `EI_Semana03_Sensores_Inductivos_Capacitivos_NAMUR_FactoryIO_CODESYS.pdf`
  5. `EI_Semana04_Parte1_Sensores_Fotoelectricos_y_Proximidad.pdf`
  6. `EI_Semana04_Parte2_Modbus_TCP_CODESYS_FactoryIO_Contadores.pdf`
  7. `EI_Semana05_Arquitectura_Sensorica_Pesaje_PID_OEE.pdf`
  8. `EI_Semana06_Parte1_Puente_Wheatstone_Balanza_Industrial_OEE.pdf`
  9. `EI_Semana06_Parte2_Clasificacion_FactoryIO_CODESYS.pdf`
  10. `EI_Semana07_Parte1_Escalamiento_Analogico_CODESYS_FactoryIO.pdf`
  11. `EI_Semana07_Parte2_Acondicionamiento_Senales_Control_PID.pdf`
  12. `EI_Semana09_Parte1_Diseno_Tableros_PID_Bloques_ES_PLC.pdf`
  13. `EI_Semana09_Parte2_Tabla_ES_Memoria_PLC_y_Tableros_Control.pdf`
  14. `EI_Semana10_Parte1_Normativa_Diagramas_Electricos_y_EPLAN.pdf`
  15. `EI_Semana11_Parte1_Tableros_Electricos_EPLAN_IEC.pdf`
  16. `EI_Semana11_Parte2_Sensores_Ultrasonicos_Analogicas_Salidas_EPLAN.pdf`
  17. `EI_Semana12_Parte1_Planos_Electricos_EPLAN_Portada_Cajetin_BOM_Borneras.pdf`
  18. `EI_Semana14_Parte1_Tableros_Protecciones_y_Variadores_de_Frecuencia.pdf`
  19. `EI_Semana14_Parte2_Dimensionamiento_Sistemas_Automaticos.pdf`


## 9. MATEMÁTICA APLICADA A LA ROBÓTICA (13/13 PDFs)
- **Carpeta:** `C:\Users\Lenovo\Documents\RESUMENES\MATEMATICA APLICADA A LA ROBOTICA`
- **Estado:** 100% completado (13 clases procesadas, sin diagramas ASCII, con código MATLAB/Simulink, ecuaciones KaTeX e imágenes).
- **PDFs generados:**
  1. `MAR_Semana01_Sistemas_de_Coordenadas_y_Cinematica_SCARA.pdf`
  2. `MAR_Semana02_MTH_y_Angulos_de_Euler.pdf`
  3. `MAR_Semana03_Cinematica_Directa_MTH_6GDL.pdf`
  4. `MAR_Semana04_Rutas_Alternativas_Transformaciones_6GDL.pdf`
  5. `MAR_Semana06_Evaluacion_PC2_Cinematica_Alternativa.pdf`
  6. `MAR_Semana07_Algebra_Cuaternios_Cinematica_Directa.pdf`
  7. `MAR_Semana09_Jacobiano_Singularidades_Control_Cinematico.pdf`
  8. `MAR_Semana10_Interpolador_Cubico_y_Dinamica_Lagrange.pdf`
  9. `MAR_Semana11_Dinamica_2GDL_e_Interpoladores.pdf`
  10. `MAR_Semana12_Control_PID_y_Trayectorias.pdf`
  11. `MAR_Semana13_Lineamientos_Trabajo_Final_3GDL.pdf`
  12. `MAR_Semana14_Cinematica_Inversa_Atan2_PC4.pdf`
  13. `MAR_Semana15_Control_PID_NoLineal_Sintonizacion_2GDL.pdf`


## 10. MDS — Metodología para Data Science (14/14 PDFs)
- **Carpeta:** `C:\Users\Lenovo\Documents\RESUMENES\MDS`
- **Estado:** 100% completado (14 clases procesadas, sin diagramas ASCII, con código Python/SQL/Streamlit, ecuaciones KaTeX e imágenes).
- **PDFs generados:**
  1. `MDS_Semana01_Fundamentos_Data_Science_Taxonomia_Roles.pdf`
  2. `MDS_Semana02_Metodologias_Data_Science_Agilidad.pdf`
  3. `MDS_Semana03_Comprension_Negocio_Datos.pdf`
  4. `MDS_Semana04_Preprocesamiento_y_Transformacion_de_Datos.pdf`
  5. `MDS_Semana05_Preparacion_Datos_Transicion_Modelado.pdf`
  6. `MDS_Semana06_Modelado_CRISP_DM_Tipos_Analisis.pdf`
  7. `MDS_Semana09_Modelado_Clasificacion_Supervisada.pdf`
  8. `MDS_Semana10_Parte1_Modelado_Regresion_CRISPDM.pdf`
  9. `MDS_Semana10_Parte2_Modelado_Regresion_CRISP_DM.pdf`
  10. `MDS_Semana11_Evaluacion_CRISP_DM.pdf`
  11. `MDS_Semana12_Despliegue_CRISP_DM_MLOps.pdf`
  12. `MDS_Semana13_Despliegue_CRISPDM_MLOps_Streamlit.pdf`
  13. `MDS_Semana14_Estrategias_y_Casos_Data_Science.pdf`
  14. `MDS_Semana15_Presentaciones_Finales_CRISP_DM.pdf`


## 11. MECÁNICA PARA INGENIEROS (14/14 PDFs)
- **Carpeta:** `C:\Users\Lenovo\Documents\RESUMENES\MECANICA PARA INGENIEROS`
- **Estado:** 100% completado (14 clases únicas procesadas; `SEM1.mp4` estaba duplicado en Drive, sin diagramas ASCII, con ecuaciones KaTeX e imágenes).
- **PDFs generados:**
  1. `MPI_Semana01_Sistemas_de_Fuerzas_y_Momentos.pdf`
  2. `MPI_Semana02_Equilibrio_Cuerpo_Rigido_2D_3D.pdf`
  3. `MPI_Semana03_Armaduras_Nudos_y_Cortes.pdf`
  4. `MPI_Semana04_Centroides_Pappus_Fuerzas_Distribuidas.pdf`
  5. `MPI_Semana05_Cargas_Distribuidas_Fuerzas_Internas_DFC_DMF.pdf`
  6. `MPI_Semana06_Rozamiento_Seco_y_Cunas.pdf`
  7. `MPI_Semana07_Friccion_en_Poleas_y_Trabajo_Virtual.pdf`
  8. `MPI_Semana09_Cinematica_Particula_Coordenadas.pdf`
  9. `MPI_Semana10_Movimientos_Ligados_Cinetica_Trabajo_Energia.pdf`
  10. `MPI_Semana11_Trabajo_Energia_Impulso_Momento.pdf`
  11. `MPI_Semana12_Cinematica_Plana_Cuerpos_Rigidos.pdf`
  12. `MPI_Semana13_Cinematica_Plana_CIR_Rodadura_Coriolis.pdf`
  13. `MPI_Semana14_Cinetica_Trabajo_Energia_Cuerpo_Rigido.pdf`
  14. `MPI_Semana15_Vibraciones_Mecanicas.pdf`


## 12. PDI — Procesamiento Digital de Imágenes (6/6 PDFs)
- **Carpeta:** `C:\Users\Lenovo\Documents\RESUMENES\PDI`
- **Estado:** 100% completado (6 clases procesadas, sin diagramas ASCII, con ecuaciones KaTeX, código e imágenes).
- **PDFs generados:**
  1. `PDI_Semana03_Bancos_Filtros_Subbandas_Multirresolucion.pdf`
  2. `PDI_Semana06_Fundamentos_y_Modelos_de_Color.pdf`
  3. `PDI_Semana12_Geometria_de_la_Imagen_y_Coordenadas_Homogeneas.pdf`
  4. `PDI_Ejercicios_PC2_Color_Optica_Video.pdf`
  5. `PDI_Ejercicios_PC3_Parte1_Transformaciones_Geometricas_y_Momentos.pdf`
  6. `PDI_Ejercicios_PC3_Parte2_Histogramas_Proyecciones_Distancias.pdf`


## 13. PI — Proyecto de Investigación (10/10 PDFs)
- **Carpeta:** `C:\Users\Lenovo\Documents\RESUMENES\PI`
- **Estado:** 100% completado (10 clases procesadas, sin diagramas ASCII, con tablas, plantillas e imágenes).
- **PDFs generados:**
  1. `PI_Semana01_Reglamento_y_Formulacion_Proyecto.pdf`
  2. `PI_Semana02_Busqueda_Estado_del_Arte_Scopus_WoS.pdf`
  3. `PI_Semana03_Zotero_Scopus_y_Lineamientos_EX1.pdf`
  4. `PI_Semana04_Exposicion2_Situacion_Problematica_Estado_del_Arte.pdf`
  5. `PI_Semana07_Estado_del_Arte_Patentes_y_Trabajo_Parcial.pdf`
  6. `PI_Semana09_Resumen_Justificacion_EX3.pdf`
  7. `PI_Semana10_Exposicion3_y_Arbol_de_Objetivos.pdf`
  8. `PI_Semana11_Indicaciones_Exposicion3_SMP.pdf`
  9. `PI_Semana14_Objetivos_Cronograma_Alcances_Viabilidad.pdf`
  10. `PI_Semana15_Viabilidad_Proyecto_y_Trabajo_Final.pdf`


## 14. PROGRAMACIÓN DE COMPUTADORAS (14/14 PDFs)
- **Carpeta:** `C:\Users\Lenovo\Documents\RESUMENES\PROGRAMACION DE COMPUTADORAS`
- **Estado:** 100% completado (14 clases procesadas: semanas 1–7 y 9–15, sin diagramas ASCII, con código Python completo, ecuaciones KaTeX e imágenes).
- **PDFs generados:**
  1. `PROG_Semana01_Introduccion_Python_Jupyter_ES_FStrings.pdf`
  2. `PROG_Semana02_Estructuras_Control_Excepciones_Aleatorios.pdf`
  3. `PROG_Semana03_Listas_y_Tuplas.pdf`
  4. `PROG_Semana04_Funciones_Lambda_Map_Filter.pdf`
  5. `PROG_Semana05_Cadenas_y_Archivos_Texto.pdf`
  6. `PROG_Semana06_Conjuntos_y_Diccionarios.pdf`
  7. `PROG_Semana07_Archivos_CSV_y_Datetime.pdf`
  8. `PROG_Semana09_Programacion_Orientada_a_Objetos.pdf`
  9. `PROG_Semana10_Decoradores_y_Metodos_Magicos_POO.pdf`
  10. `PROG_Semana11_NumPy_Arreglos_Vectorizacion.pdf`
  11. `PROG_Semana12_Matplotlib_Graficos2D.pdf`
  12. `PROG_Semana13_Tkinter_GUI.pdf`
  13. `PROG_Semana14_Tkinter_Eventos_Widgets.pdf`
  14. `PROG_Semana15_POO_Tkinter_CSV_Excepciones.pdf`


## 15. SENSORES Y ACTUADORES (3/3 PDFs)
- **Carpeta:** `C:\Users\Lenovo\Documents\RESUMENES\SENSORES Y ACTUADORES`
- **Estado:** 100% completado (3 clases procesadas, sin diagramas ASCII, con ecuaciones KaTeX, lógica PLC Ladder e imágenes).
- **PDFs generados:**
  1. `SA_Semana06_Practica_Calificada_1_Control_Termico_Higrometrico.pdf`
  2. `SA_Semana11_PLC_Ladder_LogixPro_OSR_Enclavamientos.pdf`
  3. `SA_Semana13_Variadores_de_Frecuencia_y_Motores_Trifasicos.pdf`


## 16. SEÑALES Y SISTEMAS (6/6 PDFs)
- **Carpeta:** `C:\Users\Lenovo\Documents\RESUMENES\SENALES Y SISTEMAS`
- **Estado:** 100% completado (6 clases procesadas, sin diagramas ASCII, con ecuaciones KaTeX, código MATLAB e imágenes).
- **PDFs generados:**
  1. `SS_Semana06_Parte2_Diseno_Filtros_Chebyshev_Butterworth.pdf`
  2. `SS_Semana07_Parte1_Bode_Fase_Filtros_Segundo_Orden.pdf`
  3. `SS_Semana11_Parte1_PDF_CDF_Promedios_Estadisticos.pdf`
  4. `SS_Semana13_Procesos_Estocasticos_WSS_PSD.pdf`
  5. `SS_Semana14_Procesos_Estocasticos_Modulacion_AM_y_Filtrado_Lineal.pdf`
  6. `SS_Semana15_Procesos_Estocasticos_Ergodicidad_DEP_y_Filtrado_Butterworth.pdf`


## 17. PDFs Maestros por Curso (16/16 Completados)
Cada carpeta de curso incluye ahora un **PDF Maestro** que sintetiza los temas más importantes, cómo funciona cada método/sistema, todas sus fórmulas en LaTeX, reglas de decisión y código clave:

1. **IC3:** [IC3_PDF_Maestro_Control_Avanzado.pdf](file:///C:/Users/Lenovo/Documents/RESUMENES/IC3/IC3_PDF_Maestro_Control_Avanzado.pdf)
2. **RESISTENCIA DE MATERIALES:** [RM_PDF_Maestro_Resistencia_de_Materiales.pdf](file:///C:/Users/Lenovo/Documents/RESUMENES/RESISTENCIA%20DE%20MATERIALES/RM_PDF_Maestro_Resistencia_de_Materiales.pdf)
3. **CONTROL 1:** [C1_PDF_Maestro_Control_1.pdf](file:///C:/Users/Lenovo/Documents/RESUMENES/CONTROL%201/C1_PDF_Maestro_Control_1.pdf)
4. **BIOINGENIERIA:** [BIO_PDF_Maestro_Bioingenieria.pdf](file:///C:/Users/Lenovo/Documents/RESUMENES/BIOINGENIERIA/BIO_PDF_Maestro_Bioingenieria.pdf)
5. **CPI:** [CPI_PDF_Maestro_CPI.pdf](file:///C:/Users/Lenovo/Documents/RESUMENES/CPI/CPI_PDF_Maestro_CPI.pdf)
6. **DSM:** [DSM_PDF_Maestro_DSM.pdf](file:///C:/Users/Lenovo/Documents/RESUMENES/DSM/DSM_PDF_Maestro_DSM.pdf)
7. **MANUFACTURA Y CIENCIA DE MATERIALES:** [MCM_PDF_Maestro_Manufactura_y_Materiales.pdf](file:///C:/Users/Lenovo/Documents/RESUMENES/MANUFACTURA%20Y%20CIENCIA%20DE%20MATERIALES/MCM_PDF_Maestro_Manufactura_y_Materiales.pdf)
8. **EI:** [EI_PDF_Maestro_EI.pdf](file:///C:/Users/Lenovo/Documents/RESUMENES/EI/EI_PDF_Maestro_EI.pdf)
9. **MATEMÁTICA APLICADA A LA ROBÓTICA:** [MAR_PDF_Maestro_Matematica_Robotica.pdf](file:///C:/Users/Lenovo/Documents/RESUMENES/MATEMATICA%20APLICADA%20A%20LA%20ROBOTICA/MAR_PDF_Maestro_Matematica_Robotica.pdf)
10. **MDS:** [MDS_PDF_Maestro_Metodologia_Data_Science.pdf](file:///C:/Users/Lenovo/Documents/RESUMENES/MDS/MDS_PDF_Maestro_Metodologia_Data_Science.pdf)
11. **MECÁNICA PARA INGENIEROS:** [MPI_PDF_Maestro_Mecanica_Ingenieros.pdf](file:///C:/Users/Lenovo/Documents/RESUMENES/MECANICA%20PARA%20INGENIEROS/MPI_PDF_Maestro_Mecanica_Ingenieros.pdf)
12. **PDI:** [PDI_PDF_Maestro_Procesamiento_Imagenes.pdf](file:///C:/Users/Lenovo/Documents/RESUMENES/PDI/PDI_PDF_Maestro_Procesamiento_Imagenes.pdf)
13. **PI:** [PI_PDF_Maestro_Proyecto_Investigacion.pdf](file:///C:/Users/Lenovo/Documents/RESUMENES/PI/PI_PDF_Maestro_Proyecto_Investigacion.pdf)
14. **PROGRAMACIÓN DE COMPUTADORAS:** [PROG_PDF_Maestro_Programacion_Python.pdf](file:///C:/Users/Lenovo/Documents/RESUMENES/PROGRAMACION%20DE%20COMPUTADORAS/PROG_PDF_Maestro_Programacion_Python.pdf)
15. **SENSORES Y ACTUADORES:** [SA_PDF_Maestro_Sensores_Actuadores.pdf](file:///C:/Users/Lenovo/Documents/RESUMENES/SENSORES%20Y%20ACTUADORES/SA_PDF_Maestro_Sensores_Actuadores.pdf)
16. **SEÑALES Y SISTEMAS:** [SS_PDF_Maestro_Senales_Sistemas.pdf](file:///C:/Users/Lenovo/Documents/RESUMENES/SENALES%20Y%20SISTEMAS/SS_PDF_Maestro_Senales_Sistemas.pdf)
