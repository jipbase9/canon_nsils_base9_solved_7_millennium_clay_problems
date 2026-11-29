# -*- coding: utf-8 -*-
"""
Modulo Streamlit: Resolucion a los 7 Problemas del Milenio (ES / EN).

Reune los 7 tratados de los Problemas del Milenio en el canon Base 9,
junto con la explicacion de Logica de Octavas y el Protocolo de 7 Pasos.
"""

import streamlit as st

from modulos.problemas_data import TRATADOS_BILINGUE, OCTAVE_LOGIC_INFO
from modulos.problemas_verificadores import VERIFICADORES


TEXTOS_UI = {
    "es": {
        "header": "Resolucion a los 7 Problemas del Milenio",
        "caption": (
            "Los 7 Problemas del Milenio reformulados y verificados en el canon Base 9 "
            "mediante Logica de Octavas y aritmetica exacta en `Fraction`."
        ),
        "tabs": [
            "Lista de Tratados",
            "Detalle y Reformulacion",
            "Logica de Octavas y Metodo",
            "Test de Verificacion",
            "Resumen",
        ],
        "lista_sub": "Los 7 Problemas del Milenio en Base 9",
        "tabla_header": "| ID | Tratado | Estado Euclidiano | Estado Base 9 | Frecuencia |",
        "metric_total": "Total de problemas",
        "metric_verif": "Verificados en Base 9",
        "detalle_sub": "Detalle y Reformulacion",
        "select_label": "Selecciona un problema del milenio",
        "lbl_original": "Problema original:",
        "lbl_base10": "Estado en Base 10:",
        "lbl_base9": "Reformulacion en Base 9:",
        "lbl_explicacion": "Explicacion de la reformulacion:",
        "lbl_datos": "Datos",
        "lbl_frecuencia": "Frecuencia",
        "lbl_conexion": "Conexion",
        "lbl_estado": "Estado",
        "lbl_verif_vivo": "Verificacion en vivo",
        "verif_ok": "Verificacion correcta",
        "verif_fail": "Verificacion fallida",
        "verif_err": "No verificable",
        "test_sub": "Test de Verificacion de los 7 Problemas del Milenio",
        "test_desc": "Este test verifica los 7 problemas usando `Fraction` puro.",
        "test_btn": "Ejecutar test completo",
        "test_spinner": "Ejecutando verificaciones...",
        "test_res": "Resultados",
        "test_sum": "Resumen",
        "m_total": "Total",
        "m_ok": "Correctas",
        "m_fail": "Fallidas",
        "test_all_ok": "LOS 7 PROBLEMAS DEL MILENIO VERIFICADOS",
        "resumen_sub": "Resumen de los 7 Problemas del Milenio",
        "res_prob": "Problema:",
        "res_form": "Reformulacion:",
        "res_freq": "Frecuencia:",
        "res_est": "Estado:",
    },
    "en": {
        "header": "Solution to the 7 Millennium Problems",
        "caption": (
            "The 7 Millennium Problems reformulated and verified in the Base 9 canon "
            "via Octave Logic and exact `Fraction` arithmetic."
        ),
        "tabs": [
            "Treatises List",
            "Detail & Reformulation",
            "Octave Logic & Method",
            "Verification Test",
            "Summary",
        ],
        "lista_sub": "The 7 Millennium Problems in Base 9",
        "tabla_header": "| ID | Treatise | Euclidean Status | Base 9 Status | Frequency |",
        "metric_total": "Total problems",
        "metric_verif": "Verified in Base 9",
        "detalle_sub": "Detail & Reformulation",
        "select_label": "Select a Millennium Problem",
        "lbl_original": "Original problem:",
        "lbl_base10": "Base 10 status:",
        "lbl_base9": "Base 9 reformulation:",
        "lbl_explicacion": "Explanation of reformulation:",
        "lbl_datos": "Data",
        "lbl_frecuencia": "Frequency",
        "lbl_conexion": "Connection",
        "lbl_estado": "Status",
        "lbl_verif_vivo": "Live verification",
        "verif_ok": "Verification passed",
        "verif_fail": "Verification failed",
        "verif_err": "Not verifiable",
        "test_sub": "Verification Test of the 7 Millennium Problems",
        "test_desc": "This test verifies all 7 problems using pure `Fraction` arithmetic.",
        "test_btn": "Run full test",
        "test_spinner": "Running verifications...",
        "test_res": "Results",
        "test_sum": "Summary",
        "m_total": "Total",
        "m_ok": "Passed",
        "m_fail": "Failed",
        "test_all_ok": "ALL 7 MILLENNIUM PROBLEMS VERIFIED",
        "resumen_sub": "Summary of the 7 Millennium Problems",
        "res_prob": "Problem:",
        "res_form": "Reformulation:",
        "res_freq": "Frequency:",
        "res_est": "Status:",
    },
}


def _limpiar_latex(expr: str) -> str:
    """Elimina delimitadores $ o $$ externos para pasarlo limpio a st.latex()."""
    expr = expr.strip()
    if expr.startswith("$$") and expr.endswith("$$"):
        return expr[2:-2].strip()
    if expr.startswith("$") and expr.endswith("$"):
        return expr[1:-1].strip()
    return expr


def _render_texto_con_formulas(texto: str):
    """Renderiza parrafos que mezclan texto y formulas LaTeX en Streamlit."""
    st.markdown(texto)


def _render_tarjeta_dato(etiqueta: str, valor_latex: str):
    """Renderiza una tarjeta de dato con soporte completo para formulas LaTeX."""
    with st.container(border=True):
        st.caption(etiqueta)
        st.markdown(f"#### {valor_latex}")


def _ejecutar_verificador(fn, lang):
    """Ejecuta una funcion verificadora pasando lang si lo admite."""
    try:
        return fn(lang=lang)
    except TypeError:
        return fn()


def render(tema_actual):
    col_title, col_lang = st.columns([4, 1])
    with col_lang:
        idioma_sel = st.radio(
            "Idioma / Language",
            ["🇪🇸 Español", "🇬🇧 English"],
            horizontal=True,
            label_visibility="collapsed",
            key="milenio7_lang_switch",
        )

    lang = "en" if "English" in idioma_sel else "es"
    t_ui = TEXTOS_UI[lang]
    tratados = TRATADOS_BILINGUE[lang]
    metodo_info = OCTAVE_LOGIC_INFO[lang]

    with col_title:
        st.header(t_ui["header"])
    st.caption(t_ui["caption"])

    tab_lista, tab_detalle, tab_metodo, tab_test, tab_resumen = st.tabs(t_ui["tabs"])

    # ============================================================
    # TAB 1: LISTA
    # ============================================================
    with tab_lista:
        st.subheader(t_ui["lista_sub"])

        filas_md = [
            t_ui["tabla_header"],
            "| :---: | :--- | :--- | :--- | :---: |",
        ]
        for t in tratados:
            freq_md = t.get("frecuencia_latex", t["frecuencia"])
            filas_md.append(
                f"| {t['id']} | {t['nombre']} | {t['estado_euclidiano']} | "
                f"{t['estado']} | {freq_md} |"
            )
        st.markdown("\n".join(filas_md))

        st.markdown("---")
        col1, col2 = st.columns(2)
        with col1:
            st.metric(t_ui["metric_total"], len(tratados))
        with col2:
            verificados = sum(1 for t in tratados if t["tipo"] == "demostrado")
            st.metric(t_ui["metric_verif"], verificados)

    # ============================================================
    # TAB 2: DETALLE
    # ============================================================
    with tab_detalle:
        st.subheader(t_ui["detalle_sub"])

        tratado_sel = st.selectbox(
            t_ui["select_label"],
            tratados,
            format_func=lambda t: f"{t['id']}. {t['nombre']}",
            key=f"milenio7_detalle_sel_{lang}",
        )

        st.markdown("---")

        col1, col2 = st.columns([2, 1])

        with col1:
            st.markdown(f"### {tratado_sel['nombre']}")

            st.markdown(f"**{t_ui['lbl_original']}**")
            st.info(tratado_sel["problema_original"])

            st.markdown(f"**{t_ui['lbl_base10']}**")
            st.warning(tratado_sel["estado_euclidiano"])

            st.markdown(f"**{t_ui['lbl_base9']}**")
            st.latex(_limpiar_latex(tratado_sel["reformulacion"]))

            st.markdown(f"**{t_ui['lbl_explicacion']}**")
            _render_texto_con_formulas(tratado_sel["explicacion"])

        with col2:
            st.markdown(f"### {t_ui['lbl_datos']}")
            _render_tarjeta_dato(
                t_ui["lbl_frecuencia"],
                tratado_sel.get("frecuencia_latex", tratado_sel["frecuencia"]),
            )
            _render_tarjeta_dato(
                t_ui["lbl_conexion"],
                tratado_sel.get("conexion_latex", tratado_sel["conexion"]),
            )
            _render_tarjeta_dato(
                t_ui["lbl_estado"],
                tratado_sel["estado"],
            )

        st.markdown("---")
        st.markdown(f"### {t_ui['lbl_verif_vivo']}")

        if tratado_sel["id"] in VERIFICADORES:
            try:
                ok, detalle = _ejecutar_verificador(VERIFICADORES[tratado_sel["id"]], lang)
                if ok:
                    st.success(f"{t_ui['verif_ok']}: {detalle}")
                else:
                    st.error(f"{t_ui['verif_fail']}: {detalle}")
            except Exception as e:
                st.warning(f"{t_ui['verif_err']}: {e}")

    # ============================================================
    # TAB 3: LOGICA DE OCTAVAS Y METODO
    # ============================================================
    with tab_metodo:
        st.subheader(metodo_info["titulo"])
        _render_texto_con_formulas(metodo_info["intro"])
        st.latex(r"A \otimes \varphi_9^{p/q} \longrightarrow A \otimes \varphi_9^{k},\quad k \in \mathbb{Z}")

        st.markdown("---")
        st.markdown(f"### {metodo_info['pasos_titulo']}")
        for paso in metodo_info["pasos"]:
            st.markdown(f"- {paso}")

    # ============================================================
    # TAB 4: TEST
    # ============================================================
    with tab_test:
        st.subheader(t_ui["test_sub"])
        st.markdown(t_ui["test_desc"])

        if st.button(t_ui["test_btn"], type="primary", key=f"milenio7_run_test_{lang}"):
            with st.spinner(t_ui["test_spinner"]):
                resultados = []

                for t in tratados:
                    tid = t["id"]
                    if tid in VERIFICADORES:
                        ok, det = _ejecutar_verificador(VERIFICADORES[tid], lang)
                        resultados.append((f"{tid}. {t['nombre']}", ok, det))

                st.markdown("---")
                st.markdown(f"### {t_ui['test_res']}")

                for nombre, ok, det in resultados:
                    if ok:
                        st.success(f"{nombre}: {det}")
                    else:
                        st.error(f"{nombre}: {det}")

                total = len(resultados)
                correctas = sum(1 for _, ok, _ in resultados if ok)

                st.markdown("---")
                st.markdown(f"### {t_ui['test_sum']}")
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric(t_ui["m_total"], total)
                with col2:
                    st.metric(t_ui["m_ok"], correctas)
                with col3:
                    st.metric(t_ui["m_fail"], total - correctas)

                if correctas == total:
                    st.balloons()
                    st.success(t_ui["test_all_ok"])

    # ============================================================
    # TAB 5: RESUMEN
    # ============================================================
    with tab_resumen:
        st.subheader(t_ui["resumen_sub"])

        for t in tratados:
            with st.expander(f"{t['id']}. {t['nombre']}"):
                st.markdown(f"**{t_ui['res_prob']}** {t['problema_original']}")
                st.markdown(f"**{t_ui['res_form']}**")
                st.latex(_limpiar_latex(t["reformulacion"]))
                freq_res = t.get("frecuencia_latex", t["frecuencia"])
                st.markdown(f"**{t_ui['res_freq']}** {freq_res}")
                st.markdown(f"**{t_ui['res_est']}** {t['estado']}")


__all__ = ["render"]