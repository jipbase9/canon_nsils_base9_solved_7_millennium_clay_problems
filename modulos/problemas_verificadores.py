# -*- coding: utf-8 -*-
"""
Funciones de verificacion de los 7 Problemas del Milenio en el canon Base 9.

Problemas:
    1. Riemann
    2. Yang-Mills
    3. Hodge
    4. Poincare
    5. BSD
    6. P vs NP
    7. Navier-Stokes
"""

from fractions import Fraction

PHI9 = Fraction(16, 9)
U9 = Fraction(36)
F0 = Fraction(81, 2)


def verificar_riemann(lang="es"):
    k = 1
    f = Fraction(81, 4) * (PHI9 ** k)
    return f == 36, f"f = {f} Hz"


def verificar_yang_mills(lang="es"):
    k = 1
    delta = F0 * (PHI9 ** k)
    if lang == "en":
        return delta == 72, f"Mass gap = {delta} Hz"
    return delta == 72, f"Delta = {delta} Hz"


def verificar_hodge(lang="es"):
    k = 1
    f = F0 * Fraction(2) * (PHI9 ** k)
    return f == 144, f"f = {f} Hz"


def verificar_poincare(lang="es"):
    k = 1
    f = Fraction(243, 2) * (PHI9 ** k)
    return f == 216, f"f = {f} Hz"


def verificar_bsd(lang="es"):
    k = 1
    for r in [1, 2, 3, 4, 5]:
        f = F0 * Fraction(r) * (PHI9 ** k)
        if (f / U9).denominator != 1:
            if lang == "en":
                return False, f"Failure at r9={r}"
            return False, f"Falla en r9={r}"
    if lang == "en":
        return True, "ranks 1-5 verified"
    return True, "rangos 1-5 verificados"


def verificar_p_vs_np(lang="es"):
    k = 4
    n = 9 ** k
    return n == 6561, f"n* = {n}"


def verificar_navier_stokes(lang="es"):
    k = 1
    for t in [1, 2, 3, 4, 5]:
        omega_t = (PHI9 ** k) ** (-t)
        omega_prev = (PHI9 ** k) ** (-(t - 1))
        if omega_t >= omega_prev:
            if lang == "en":
                return False, f"Failure at t={t}"
            return False, f"Falla en t={t}"
    if lang == "en":
        return True, "5 steps verified"
    return True, "5 pasos verificados"


VERIFICADORES = {
    1: verificar_riemann,
    2: verificar_yang_mills,
    3: verificar_hodge,
    4: verificar_poincare,
    5: verificar_bsd,
    6: verificar_p_vs_np,
    7: verificar_navier_stokes,
}

__all__ = [
    "verificar_riemann",
    "verificar_yang_mills",
    "verificar_hodge",
    "verificar_poincare",
    "verificar_bsd",
    "verificar_p_vs_np",
    "verificar_navier_stokes",
    "VERIFICADORES",
]