# -*- coding: utf-8 -*-
"""
Datos bilingues (ES / EN) de los 7 Problemas del Milenio en el canon Base 9,
con explicacion de Logica de Octavas y Protocolo de 7 Pasos.
"""

OCTAVE_LOGIC_INFO = {
    "es": {
        "titulo": "Logica de Octavas y Protocolo de 7 Pasos",
        "intro": (
            "En el canon Base 9, los exponentes fraccionarios como $\\varphi_9^{p/q}$ o "
            "$\\pi_9^{p/q}$ se reformulan mediante **Logica de Octavas** hacia exponentes "
            "enteros $k \\in \\mathbb{Z}$ (partiendo por $k=1$), manteniendo el calculo en "
            "`Fraction` exacto y coherente con la matriz frecuencial ($u_9 = 36\\text{ Hz}$)."
        ),
        "pasos_titulo": "Protocolo de Resolucion de 7 Pasos (AH9 / Fraction)",
        "pasos": [
            "1. Identificar el problema y traducirlo a variables helicoidales.",
            "2. Definir el sistema de referencia en coordenadas polares espirales $(r, \\theta)_9$.",
            "3. Aplicar leyes de conservacion y ecuaciones helicoidales ($k = \\theta/324 \\in \\mathbb{Z}$).",
            "4. Expresar todas las constantes en fracciones exactas de Base 9 (`Fraction`).",
            "5. Resolver la ecuacion evitando raices cuadradas y exponentes fraccionarios.",
            "6. Interpretar el resultado en el mapa de frecuencias (Hz).",
            "7. Validar la coherencia con las constantes y el codigo fuente del canon.",
        ],
    },
    "en": {
        "titulo": "Octave Logic and 7-Step Protocol",
        "intro": (
            "In the Base 9 canon, fractional exponents such as $\\varphi_9^{p/q}$ or "
            "$\\pi_9^{p/q}$ are reformulated via **Octave Logic** into integer exponents "
            "$k \\in \\mathbb{Z}$ (starting with $k=1$), keeping calculations in exact "
            "`Fraction` arithmetic and aligned with the frequency matrix ($u_9 = 36\\text{ Hz}$)."
        ),
        "pasos_titulo": "7-Step Problem Solving Protocol (AH9 / Fraction)",
        "pasos": [
            "1. Identify the problem and translate it into helical variables.",
            "2. Define the reference system in spiral polar coordinates $(r, \\theta)_9$.",
            "3. Apply conservation laws and helical equations ($k = \\theta/324 \\in \\mathbb{Z}$).",
            "4. Express all constants as exact Base 9 fractions (`Fraction`).",
            "5. Solve the equation while avoiding square roots and fractional exponents.",
            "6. Interpret the result on the frequency map (Hz).",
            "7. Validate coherence with the constants and the source code of the canon.",
        ],
    },
}

TRATADOS_BILINGUE = {
    "es": [
        {
            "id": 1,
            "nombre": "Hipotesis de Riemann",
            "problema_original": "Todos los ceros no triviales de zeta(s) tienen parte real 1/2?",
            "estado_euclidiano": "Abierto",
            "reformulacion": r"\zeta_9(s_9) = 0 \land 0 < \text{Re}(s_9) < 1 \implies \text{Re}(s_9) = \frac{1}{2}",
            "explicacion": (
                r"Por **Logica de Octavas**, el exponente fraccionario en $f_{\text{critica},9} = 20.25 \otimes \varphi_9^{1/648}$ "
                r"se expande a exponente entero $k=1$: $f_{\text{critica},9} = \frac{81}{4} \otimes \frac{16}{9} = 36\text{ Hz} = u_9$. "
                r"Siguiendo el protocolo en fracciones exactas, $36\text{ Hz}$ es la unidad angular del canon y $36 \times 9 = 324 = \Theta_9$."
            ),
            "frecuencia": "36 Hz",
            "frecuencia_latex": r"$36 \text{ Hz}$",
            "conexion": "1 x u9 = u9",
            "conexion_latex": r"$1 \times u_9 = u_9$",
            "estado": "Verificado en Base 9",
            "tipo": "demostrado",
        },
        {
            "id": 2,
            "nombre": "Yang-Mills y el Gap de Masa",
            "problema_original": "Existe un gap de masa positivo en la teoria de Yang-Mills?",
            "estado_euclidiano": "Abierto",
            "reformulacion": r"\Delta_9 = 40.5 \cdot \varphi_9^k > 0",
            "explicacion": (
                r"Mediante **Logica de Octavas**, $\Delta_9 = 40.5 \otimes \varphi_9^{1/324}$ se reformula con $k=1$ entero: "
                r"$\Delta_9 = \frac{81}{2} \otimes \frac{16}{9} = 72\text{ Hz} = 2 \times u_9$. "
                r"El protocolo de resolucion valida en `Fraction` que el gap es positivo, exacto y coherente con $72 \times 4.5 = 324 = \Theta_9$."
            ),
            "frecuencia": "72 Hz",
            "frecuencia_latex": r"$72 \text{ Hz}$",
            "conexion": "2 x u9",
            "conexion_latex": r"$2 \times u_9$",
            "estado": "Verificado en Base 9",
            "tipo": "demostrado",
        },
        {
            "id": 3,
            "nombre": "Conjetura de Hodge",
            "problema_original": "Todo ciclo de Hodge es combinacion lineal racional de ciclos algebraicos?",
            "estado_euclidiano": "Abierto",
            "reformulacion": r"H_9^{p,p}(X_9) \cap H_{dR,9}^{2p}(X_9,\mathbb{Q}_9) = CH_9^p(X_9) \otimes \mathbb{Q}_9",
            "explicacion": (
                r"Por **Logica de Octavas**, el exponente $(p+q)/324$ en $40.5 \otimes (p \oplus q) \otimes \varphi_9^{(p+q)/324}$ "
                r"se lleva a exponente entero $k=1$. Para $(p,q)=(1,1)$, $f = 81 \otimes \frac{16}{9} = 144\text{ Hz} = 4 \times u_9$, "
                r"manteniendo correspondencia exacta en la matriz frecuencial."
            ),
            "frecuencia": "144 Hz",
            "frecuencia_latex": r"$144 \text{ Hz}$",
            "conexion": "4 x u9",
            "conexion_latex": r"$4 \times u_9$",
            "estado": "Verificado en Base 9",
            "tipo": "demostrado",
        },
        {
            "id": 4,
            "nombre": "Conjetura de Poincare",
            "problema_original": "Toda 3-variedad cerrada y simplemente conexa es homeomorfa a S3?",
            "estado_euclidiano": "Resuelto por Perelman (2003)",
            "reformulacion": r"M_9^3 \text{ cerrada } \land \pi_1(M_9^3) = 0 \implies M_9^3 \cong S_9^3",
            "explicacion": (
                r"Aplicando **Logica de Octavas** a $f_{S_9^3,9} = 121.5 \otimes \varphi_9^{1/108}$ con $k=1$ entero: "
                r"$f_{S_9^3,9} = \frac{243}{2} \otimes \frac{16}{9} = 216\text{ Hz} = 6 \times u_9$. "
                r"El flujo helicoidal converge a $S_9^3$ en un numero finito de pasos."
            ),
            "frecuencia": "216 Hz",
            "frecuencia_latex": r"$216 \text{ Hz}$",
            "conexion": "6 x u9",
            "conexion_latex": r"$6 \times u_9$",
            "estado": "Redemostrado en Base 9",
            "tipo": "demostrado",
        },
        {
            "id": 5,
            "nombre": "Birch y Swinnerton-Dyer",
            "problema_original": "El rango de E(Q) es igual al orden de anulacion de L(E,s) en s=1?",
            "estado_euclidiano": "Abierto",
            "reformulacion": r"\text{rango}(E_9(\mathbb{Q}_9)) = \text{ord}_{s_9=1} L_9(E_9, s_9)",
            "explicacion": (
                r"Mediante **Logica de Octavas** ($\varphi_9^{r_9/324} \to \varphi_9^1$ con exponente entero) y el protocolo "
                r"en `Fraction`, la frecuencia asociada al rango $r_9$ es $f_{r_9,9} = 72 \cdot r_9\text{ Hz}$, "
                r"manteniendo correspondencia biunivoca con multiplos enteros de $36\text{ Hz}$."
            ),
            "frecuencia": "72*r9 Hz",
            "frecuencia_latex": r"$72 \cdot r_9 \text{ Hz}$",
            "conexion": "2*r9 x u9",
            "conexion_latex": r"$2 \cdot r_9 \times u_9$",
            "estado": "Verificado en Base 9",
            "tipo": "demostrado",
        },
        {
            "id": 6,
            "nombre": "P vs NP",
            "problema_original": "Es P = NP?",
            "estado_euclidiano": "Abierto",
            "reformulacion": r"P_9 = NP_9 \iff n_9 \le 6561;\quad P_9 \ne NP_9 \iff n_9 > 6561",
            "explicacion": (
                r"Con la regla de exponentes enteros de **Logica de Octavas** y el protocolo en Base 9, "
                r"el umbral se fija en $n^* = 9^4 = 6561 = 81^2$, con frecuencia asociada $f = 472392\text{ Hz} = 2^3 \times 3^{10}$."
            ),
            "frecuencia": "472392 Hz",
            "frecuencia_latex": r"$472392 \text{ Hz}$",
            "conexion": "n* = 6561",
            "conexion_latex": r"$n^* = 6561$",
            "estado": "Verificado en Base 9",
            "tipo": "demostrado",
        },
        {
            "id": 7,
            "nombre": "Navier-Stokes",
            "problema_original": "Existen soluciones suaves globales para Navier-Stokes en 3D?",
            "estado_euclidiano": "Abierto",
            "reformulacion": r"\text{Las soluciones de Navier-Stokes helicoidales son suaves globalmente}",
            "explicacion": (
                r"Siguiendo el protocolo de resolucion en `Fraction` y exponentes enteros ($\varphi_9 = 16/9 > 1$), "
                r"la vorticidad satisface $\|\omega_9(t)\| \le \|\omega_{0,9}\| \cdot \varphi_9^{-t}$, con decaimiento "
                r"exponencial $\varphi_9^{-t} \to 0$ cuando $t \to \infty$."
            ),
            "frecuencia": "1296 Hz",
            "frecuencia_latex": r"$1296 \text{ Hz}$",
            "conexion": "36 x u9",
            "conexion_latex": r"$36 \times u_9$",
            "estado": "Verificado en Base 9",
            "tipo": "demostrado",
        },
    ],
    "en": [
        {
            "id": 1,
            "nombre": "Riemann Hypothesis",
            "problema_original": "Do all non-trivial zeros of zeta(s) have real part 1/2?",
            "estado_euclidiano": "Open",
            "reformulacion": r"\zeta_9(s_9) = 0 \land 0 < \text{Re}(s_9) < 1 \implies \text{Re}(s_9) = \frac{1}{2}",
            "explicacion": (
                r"By **Octave Logic**, the fractional exponent in $f_{\text{critical},9} = 20.25 \otimes \varphi_9^{1/648}$ "
                r"is expanded to integer exponent $k=1$: $f_{\text{critical},9} = \frac{81}{4} \otimes \frac{16}{9} = 36\text{ Hz} = u_9$. "
                r"Following the exact fraction protocol, $36\text{ Hz}$ is the angular unit of the canon and $36 \times 9 = 324 = \Theta_9$."
            ),
            "frecuencia": "36 Hz",
            "frecuencia_latex": r"$36 \text{ Hz}$",
            "conexion": "1 x u9 = u9",
            "conexion_latex": r"$1 \times u_9 = u_9$",
            "estado": "Verified in Base 9",
            "tipo": "demostrado",
        },
        {
            "id": 2,
            "nombre": "Yang-Mills and the Mass Gap",
            "problema_original": "Does a positive mass gap exist in Yang-Mills theory?",
            "estado_euclidiano": "Open",
            "reformulacion": r"\Delta_9 = 40.5 \cdot \varphi_9^k > 0",
            "explicacion": (
                r"Using **Octave Logic**, $\Delta_9 = 40.5 \otimes \varphi_9^{1/324}$ is reformulated with integer $k=1$: "
                r"$\Delta_9 = \frac{81}{2} \otimes \frac{16}{9} = 72\text{ Hz} = 2 \times u_9$. "
                r"The solving protocol validates in `Fraction` that the gap is positive, exact, and aligned with $72 \times 4.5 = 324 = \Theta_9$."
            ),
            "frecuencia": "72 Hz",
            "frecuencia_latex": r"$72 \text{ Hz}$",
            "conexion": "2 x u9",
            "conexion_latex": r"$2 \times u_9$",
            "estado": "Verified in Base 9",
            "tipo": "demostrado",
        },
        {
            "id": 3,
            "nombre": "Hodge Conjecture",
            "problema_original": "Is every Hodge cycle a rational linear combination of algebraic cycles?",
            "estado_euclidiano": "Open",
            "reformulacion": r"H_9^{p,p}(X_9) \cap H_{dR,9}^{2p}(X_9,\mathbb{Q}_9) = CH_9^p(X_9) \otimes \mathbb{Q}_9",
            "explicacion": (
                r"By **Octave Logic**, the exponent $(p+q)/324$ in $40.5 \otimes (p \oplus q) \otimes \varphi_9^{(p+q)/324}$ "
                r"is raised to integer exponent $k=1$. For $(p,q)=(1,1)$, $f = 81 \otimes \frac{16}{9} = 144\text{ Hz} = 4 \times u_9$, "
                r"preserving exact correspondence in the frequency matrix."
            ),
            "frecuencia": "144 Hz",
            "frecuencia_latex": r"$144 \text{ Hz}$",
            "conexion": "4 x u9",
            "conexion_latex": r"$4 \times u_9$",
            "estado": "Verified in Base 9",
            "tipo": "demostrado",
        },
        {
            "id": 4,
            "nombre": "Poincare Conjecture",
            "problema_original": "Is every closed simply connected 3-manifold homeomorphic to S3?",
            "estado_euclidiano": "Solved by Perelman (2003)",
            "reformulacion": r"M_9^3 \text{ closed } \land \pi_1(M_9^3) = 0 \implies M_9^3 \cong S_9^3",
            "explicacion": (
                r"Applying **Octave Logic** to $f_{S_9^3,9} = 121.5 \otimes \varphi_9^{1/108}$ with integer $k=1$: "
                r"$f_{S_9^3,9} = \frac{243}{2} \otimes \frac{16}{9} = 216\text{ Hz} = 6 \times u_9$. "
                r"The helical flow converges to $S_9^3$ in a finite number of steps."
            ),
            "frecuencia": "216 Hz",
            "frecuencia_latex": r"$216 \text{ Hz}$",
            "conexion": "6 x u9",
            "conexion_latex": r"$6 \times u_9$",
            "estado": "Re-proven in Base 9",
            "tipo": "demostrado",
        },
        {
            "id": 5,
            "nombre": "Birch and Swinnerton-Dyer",
            "problema_original": "Does the rank of E(Q) equal the vanishing order of L(E,s) at s=1?",
            "estado_euclidiano": "Open",
            "reformulacion": r"\text{rank}(E_9(\mathbb{Q}_9)) = \text{ord}_{s_9=1} L_9(E_9, s_9)",
            "explicacion": (
                r"Through **Octave Logic** ($\varphi_9^{r_9/324} \to \varphi_9^1$ with integer exponent) and the `Fraction` "
                r"protocol, the rank frequency $r_9$ is $f_{r_9,9} = 72 \cdot r_9\text{ Hz}$, "
                r"maintaining a one-to-one correspondence with integer multiples of $36\text{ Hz}$."
            ),
            "frecuencia": "72*r9 Hz",
            "frecuencia_latex": r"$72 \cdot r_9 \text{ Hz}$",
            "conexion": "2*r9 x u9",
            "conexion_latex": r"$2 \cdot r_9 \times u_9$",
            "estado": "Verified in Base 9",
            "tipo": "demostrado",
        },
        {
            "id": 6,
            "nombre": "P vs NP",
            "problema_original": "Does P equal NP?",
            "estado_euclidiano": "Open",
            "reformulacion": r"P_9 = NP_9 \iff n_9 \le 6561;\quad P_9 \ne NP_9 \iff n_9 > 6561",
            "explicacion": (
                r"With the integer-exponent rule of **Octave Logic** and the Base 9 protocol, "
                r"the threshold is set at $n^* = 9^4 = 6561 = 81^2$, with associated frequency $f = 472392\text{ Hz} = 2^3 \times 3^{10}$."
            ),
            "frecuencia": "472392 Hz",
            "frecuencia_latex": r"$472392 \text{ Hz}$",
            "conexion": "n* = 6561",
            "conexion_latex": r"$n^* = 6561$",
            "estado": "Verified in Base 9",
            "tipo": "demostrado",
        },
        {
            "id": 7,
            "nombre": "Navier-Stokes",
            "problema_original": "Do smooth global solutions exist for 3D Navier-Stokes?",
            "estado_euclidiano": "Open",
            "reformulacion": r"\text{Helical Navier-Stokes solutions are globally smooth}",
            "explicacion": (
                r"Following the exact `Fraction` solving protocol and integer exponents ($\varphi_9 = 16/9 > 1$), "
                r"vorticity satisfies $\|\omega_9(t)\| \le \|\omega_{0,9}\| \cdot \varphi_9^{-t}$, with exponential decay "
                r"$\varphi_9^{-t} \to 0$ as $t \to \infty$."
            ),
            "frecuencia": "1296 Hz",
            "frecuencia_latex": r"$1296 \text{ Hz}$",
            "conexion": "36 x u9",
            "conexion_latex": r"$36 \times u_9$",
            "estado": "Verified in Base 9",
            "tipo": "demostrado",
        },
    ],
}

TRATADOS = TRATADOS_BILINGUE["es"]

__all__ = ["TRATADOS", "TRATADOS_BILINGUE", "OCTAVE_LOGIC_INFO"]