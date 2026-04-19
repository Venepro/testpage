import json
from pathlib import Path
from typing import Any

import streamlit as st

from config import GLOBAL_CSS, AVISO_IDIOMA, EXCHANGE_RATES, SITE, SITE_LAST_UPDATED


def page_setup(title: str, icon: str, *, layout: str = 'wide', sidebar_state: str = 'collapsed', show_language_notice: bool = True) -> None:
    st.set_page_config(page_title=title, page_icon=icon, layout=layout, initial_sidebar_state=sidebar_state)
    st.markdown(GLOBAL_CSS, unsafe_allow_html=True)
    render_sidebar()
    if show_language_notice:
        st.markdown(AVISO_IDIOMA, unsafe_allow_html=True)


def render_sidebar(show_rates: bool = False) -> None:
    with st.sidebar:
        st.markdown(
            f"""
            <div style='text-align:center;padding:12px 0 8px'>
              <div style='font-size:28px'>🇻🇪</div>
              <div style='font-size:1rem;font-weight:900;color:#fef9ef;font-family:serif'>
                {SITE['name'].replace('Venezuela', "<span style='color:#d97706'>Venezuela</span>")}.com
              </div>
              <div style='font-size:11px;color:#d97706;font-weight:700;margin-top:4px'>{SITE['tagline']}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown('---')
        if show_rates:
            st.markdown(
                f"""
                <div style='background:rgba(52,211,153,0.1);border:1px solid rgba(52,211,153,0.3);border-radius:14px;padding:14px;text-align:center;margin-bottom:12px'>
                  <div style='font-size:11px;color:#64748b'>BCV Oficial</div>
                  <div style='font-size:1.8rem;font-weight:900;color:#34d399;font-family:monospace'>Bs. {EXCHANGE_RATES['bcv_usd']:,.2f}</div>
                  <div style='font-size:11px;color:#475569'>{SITE_LAST_UPDATED}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.markdown('---')
        st.markdown(
            f"""
            <div style='background:rgba(217,119,6,0.1);border:1px solid rgba(217,119,6,0.3);border-radius:12px;padding:12px;text-align:center;font-size:12px'>
              <strong style='color:#d97706'>📢 Anuncie aquí</strong><br>
              <span style='color:#92400e'>{SITE['email']}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_footer() -> None:
    st.markdown(
        f"""
        <div style='text-align:center;padding:28px;border-top:1px solid #1e2d4a;margin-top:40px;color:#334155;font-size:13px;line-height:1.9'>
          <div style='font-size:22px;margin-bottom:8px'>🇻🇪</div>
          <div style='font-size:18px;font-weight:800;color:#fef9ef;font-family:"Playfair Display",serif'>{SITE['domain']}</div>
          <div style='font-size:14px;color:#d97706;margin-bottom:12px'>{SITE['tagline']}</div>
          <div style='color:#64748b;font-size:13px;margin-bottom:12px'>
            📧 {SITE['email']} &nbsp;|&nbsp; 💬 {SITE['whatsapp'].replace('https://', '')} &nbsp;|&nbsp; 📸 {SITE['instagram']} &nbsp;|&nbsp; 𝕏 {SITE['twitter']}
          </div>
          <div style='color:#334155;font-size:12px'>
            © 2026 {SITE['domain']} · {SITE['city']}<br>
            Solo informativo. Para asesoramiento legal sobre sanciones OFAC consulta un abogado.<br>
            Última revisión editorial: {SITE_LAST_UPDATED}
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def data_file(name: str) -> Path:
    from config import DATA_DIR
    return DATA_DIR / name


def load_json(name: str, default: Any):
    path = data_file(name)
    if not path.exists():
        return default
    try:
        return json.loads(path.read_text(encoding='utf-8'))
    except Exception:
        return default


def save_json(name: str, payload: Any) -> None:
    path = data_file(name)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding='utf-8')


def cloud_storage_notice() -> None:
    st.info(
        'Las publicaciones guardadas localmente funcionan bien en un servidor propio. '
        'Si despliegas en un hosting efímero, conviene cambiar esta parte a una base de datos '
        '(por ejemplo Supabase, Firebase o PostgreSQL).'
    )
