"""Local Streamlit interface for the OpenLab QC sulfur dioxide module.

Run with: streamlit run app.py
This prototype does not persist records or replace controlled laboratory records.
"""
from __future__ import annotations

from datetime import date
import csv
import io

import streamlit as st

from openlab_qc.sulfur_dioxide.buchi import (
    ENDPOINT_PH_MAX,
    ENDPOINT_PH_MIN,
    calculate_buchi_ph_so2,
)
from openlab_qc.sulfur_dioxide.monier_williams import calculate_monier_williams_so2
from openlab_qc.sulfur_dioxide.quality_control import (
    DUPLICATE_CVR_LIMIT_PERCENT,
    evaluate_duplicate_pair,
    evaluate_fortification_recovery,
)

st.set_page_config(page_title="OpenLab QC | SO₂", page_icon="🔬", layout="wide")

# Scientific blue visual identity
st.markdown("""
<style>
.stApp { background: linear-gradient(180deg,#f3f8fd 0%,#ffffff 38%); }
.block-container { max-width: 1450px; padding-top: 1.8rem; padding-bottom: 3rem; }
[data-testid="stSidebar"] { background:#eef5fb; border-right:1px solid #d6e5f2; }
h1,h2,h3 { color:#0b3154; letter-spacing:-.02em; }
div[data-testid="stMetric"] { background:#fff; border:1px solid #d5e4f1; padding:14px 16px; border-radius:13px; }
.stButton > button[kind="primary"] { background:#1769aa; border-color:#1769aa; border-radius:9px; font-weight:650; }
.stButton > button[kind="primary"]:hover { background:#0b528d; border-color:#0b528d; }
.stTabs [data-baseweb="tab-list"] { gap:8px; border-bottom:1px solid #d5e4f1; }
.stTabs [data-baseweb="tab"] { border-radius:9px 9px 0 0; padding:10px 15px; }
div[data-testid="stAlert"] { border-radius:12px; }
.ol-hero { background:linear-gradient(115deg,#0b3154,#1769aa 72%,#3d8fc8); color:#fff; padding:26px 30px; border-radius:17px; margin-bottom:20px; box-shadow:0 8px 24px rgba(11,49,84,.13); }
.ol-hero h1 { color:#fff; font-size:2.1rem; margin:0 0 5px; }
.ol-hero p { color:#e5f2fc; margin:0; }
.ol-eyebrow { color:#b9dcf8; text-transform:uppercase; letter-spacing:.13em; font-size:.72rem; font-weight:700; margin-bottom:8px; }
.ol-card { background:#fff; border:1px solid #d5e4f1; border-radius:13px; padding:15px 17px; min-height:94px; }
.ol-label { color:#607b92; font-size:.75rem; text-transform:uppercase; letter-spacing:.07em; font-weight:700; }
.ol-value { color:#0b3154; font-size:1.12rem; font-weight:750; margin-top:5px; }
.ol-note { color:#667f94; font-size:.8rem; margin-top:3px; }
.ol-footer { color:#71869a; font-size:.78rem; border-top:1px solid #e1eaf2; padding-top:13px; margin-top:26px; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="ol-hero">
  <div class="ol-eyebrow">Sistema de apoyo analítico · Laboratorio</div>
  <h1>🔬 OpenLab QC</h1>
  <p>Control de calidad analítico · Módulo de dióxido de azufre (SO₂)</p>
</div>
""", unsafe_allow_html=True)

k1, k2, k3 = st.columns(3)
for col, label, value, note in [
    (k1, "Procedimientos", "ACC-003 / ACC-007", "Monier-Williams oficial y Büchi modificado"),
    (k2, "Analito", "Dióxido de azufre", "Resultado expresado como mg/kg de SO₂"),
    (k3, "Versión", "Prototipo 0.1", "Interfaz local · datos no persistentes"),
]:
    with col:
        st.markdown(
            f'<div class="ol-card"><div class="ol-label">{label}</div>'
            f'<div class="ol-value">{value}</div><div class="ol-note">{note}</div></div>',
            unsafe_allow_html=True,
        )


st.markdown("### Área de trabajo analítico")

st.warning(
    "Prototipo en desarrollo. No almacena registros, no sustituye los formatos "
    "controlados del laboratorio y no está validado para emitir resultados acreditados."
)

with st.sidebar:
    st.header("Datos del análisis")
    sample_id = st.text_input("Identificación de muestra", placeholder="Ej. M-2026-001")
    analyst = st.text_input("Analista", placeholder="Nombre o código")
    analysis_date = st.date_input("Fecha de análisis", value=date.today())
    st.divider()
    st.caption("Los datos ingresados permanecen en la sesión de esta aplicación; "
               "esta versión no los guarda en una base de datos.")

tab_single, tab_duplicate, tab_recovery, tab_info = st.tabs(
    ["Cálculo individual", "Duplicados", "Fortificación", "Métodos y criterios"]
)

def show_result(value: float) -> None:
    st.metric("Resultado de SO₂", f"{value:.4f} mg/kg")
    st.caption("Resultado calculado con la ecuación documentada para el procedimiento.")

with tab_single:
    st.markdown("### Cálculo individual de SO₂")
    method = st.radio(
        "Selecciona el procedimiento",
        ["ACC-003 · Monier-Williams oficial", "ACC-007 · Büchi modificado"],
        horizontal=True,
    )
    if method.startswith("ACC-003"):
        st.info("Masa de trabajo: 50 ± 1 g · NaOH nominal: 0,01 N · Punto final visual.")
        col1, col2, col3 = st.columns(3)
        with col1:
            mass = st.number_input("Masa real (g)", min_value=0.0, value=50.0, step=0.1, format="%.3f")
        with col2:
            titre = st.number_input("Volumen NaOH (mL)", min_value=0.0, value=0.75, step=0.01, format="%.4f")
        with col3:
            normality = st.number_input("Normalidad real NaOH (N)", min_value=0.000001, value=0.01, step=0.001, format="%.5f")
        if st.button("Calcular SO₂ · ACC-003", type="primary"):
            try:
                if not 49.0 <= mass <= 51.0:
                    st.error("La masa está fuera del intervalo indicado en ACC-003 (49–51 g).")
                else:
                    result = calculate_monier_williams_so2(titre, normality, mass)
                    show_result(result)
                    st.success("Cálculo completado. Verifica los datos contra el registro original.")
            except ValueError as exc:
                st.error(str(exc))
    else:
        st.info("Masa de trabajo: 20 ± 0,5 g · NaOH nominal: 0,01 N · pH final: 4,75–4,80.")
        c1, c2, c3 = st.columns(3)
        with c1:
            mass = st.number_input("Masa real (g)", min_value=0.0, value=20.0, step=0.1, format="%.3f", key="b_mass")
        with c2:
            titre = st.number_input("Volumen NaOH muestra (mL)", min_value=0.0, value=0.35, step=0.01, format="%.4f", key="b_titre")
        with c3:
            blank = st.number_input("Volumen NaOH blanco (mL)", min_value=0.0, value=0.05, step=0.01, format="%.4f")
        c4, c5 = st.columns(2)
        with c4:
            normality = st.number_input("Normalidad real NaOH (N)", min_value=0.000001, value=0.01, step=0.001, format="%.5f", key="b_norm")
        with c5:
            endpoint = st.number_input("pH final", min_value=0.0, max_value=14.0, value=4.78, step=0.01, format="%.2f")
        if st.button("Calcular SO₂ · ACC-007", type="primary"):
            try:
                if not 19.5 <= mass <= 20.5:
                    st.error("La masa está fuera del intervalo indicado en ACC-007 (19,5–20,5 g).")
                else:
                    result = calculate_buchi_ph_so2(titre, blank, normality, endpoint, mass)
                    show_result(result)
                    st.caption(f"Volumen corregido: {titre - blank:.4f} mL · Punto final aceptado: {ENDPOINT_PH_MIN:.2f}–{ENDPOINT_PH_MAX:.2f}")
                    st.success("Cálculo completado. Verifica los datos contra el registro original.")
            except ValueError as exc:
                st.error(str(exc))

with tab_duplicate:
    st.markdown("### Evaluación de duplicados")
    st.info(
        "El límite documentado es CVr ≤ 14,1 %. La fórmula de CV usada aquí es "
        "provisional y debe confirmarse contra el registro de validación/verificación."
    )
    method_dup = st.radio("Método de los duplicados", ["ACC-003 · Monier-Williams", "ACC-007 · Büchi"], horizontal=True, key="dup_method")
    st.caption("Ingresa los resultados individuales calculados con el mismo procedimiento.")
    d1, d2 = st.columns(2)
    with d1:
        result_1 = st.number_input("Resultado 1 (mg/kg)", min_value=0.0, value=100.0, step=0.1, key="dup1")
    with d2:
        result_2 = st.number_input("Resultado 2 (mg/kg)", min_value=0.0, value=110.0, step=0.1, key="dup2")
    if st.button("Evaluar duplicados", type="primary"):
        try:
            qc = evaluate_duplicate_pair(result_1, result_2)
            a, b, c = st.columns(3)
            a.metric("Promedio", f"{qc.mean_mg_kg:.4f} mg/kg")
            b.metric("Desviación estándar", f"{qc.standard_deviation_mg_kg:.4f}")
            c.metric("CVr provisional", f"{qc.cvr_percent:.2f} %")
            if qc.accepted:
                st.success(f"Cumple el criterio provisional: CVr ≤ {DUPLICATE_CVR_LIMIT_PERCENT:.1f} %.")
            else:
                st.error(f"No cumple el criterio: CVr supera {DUPLICATE_CVR_LIMIT_PERCENT:.1f} %. Revisar y aplicar el procedimiento de trabajo no conforme.")
            st.caption("La evaluación no sustituye la revisión del analista ni la decisión documentada del responsable técnico.")
        except ValueError as exc:
            st.error(str(exc))

with tab_recovery:
    st.markdown("### Control de fortificación")
    st.caption("Los tres valores deben expresarse en la misma base de concentración: mg/kg de SO₂.")
    r1, r2, r3 = st.columns(3)
    with r1:
        fortified = st.number_input("Resultado muestra fortificada (mg/kg)", min_value=0.0, value=30.0, step=0.1)
    with r2:
        unfortified = st.number_input("Resultado muestra sin fortificar (mg/kg)", min_value=0.0, value=20.0, step=0.1)
    with r3:
        added = st.number_input("SO₂ añadido (mg/kg)", min_value=0.000001, value=10.0, step=0.1)
    if st.button("Calcular recuperación", type="primary"):
        try:
            recovery = evaluate_fortification_recovery(fortified, unfortified, added)
            st.metric("Recuperación", f"{recovery['recovery_percent']:.2f} %")
            if recovery["accepted"]:
                st.success("Cumple el intervalo de aceptación: 80–120 %.")
            else:
                st.error("No cumple el intervalo de aceptación: 80–120 %.")
        except ValueError as exc:
            st.error(str(exc))

with tab_info:
    st.markdown("### Referencia de procedimientos")
    st.markdown(
        """
| Parámetro | ACC-003 | ACC-007 |
|---|---:|---:|
| Procedimiento | Monier-Williams oficial | Büchi modificado |
| Masa de muestra | 50 ± 1 g | 20 ± 0,5 g |
| Titulante | NaOH 0,01 N | NaOH 0,01 N |
| Punto final | Amarillo pajizo persistente | pH 4,75–4,80 |
| Corrección de blanco | No indicada en ecuación revisada | Sí |
| Recuperación | 80–120 % | 80–120 % |
| Criterio duplicados | CVr ≤ 14,1 % | CVr ≤ 14,1 % |
        """
    )
    st.warning(
        "La definición matemática de CVr debe confirmarse con el expediente de "
        "validación/verificación. No utilizar el estado automático como liberación "
        "de resultados acreditados hasta aprobar la validación del software."
    )
    st.markdown("**Trazabilidad de esta versión**")
    st.write(f"Muestra: {sample_id or 'No indicada'}")
    st.write(f"Analista: {analyst or 'No indicado'}")
    st.write(f"Fecha: {analysis_date.isoformat()}")
    st.caption("Esta versión no persiste datos ni genera registros oficiales.")

st.markdown('<div class="ol-footer">OpenLab QC · Prototipo científico de control de calidad · Uso de desarrollo y verificación.</div>', unsafe_allow_html=True)
