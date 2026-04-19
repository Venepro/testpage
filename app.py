"""
ProgresoVenezuela.com — Página Principal
"""
import streamlit as st

from components import page_setup, render_footer
from config import EXCHANGE_RATES, SITE, SITE_LAST_UPDATED

page_setup(
    title='ProgresoVenezuela.com — Tu Portal al Progreso de Venezuela',
    icon='🇻🇪',
    layout='wide',
    sidebar_state='expanded',
    show_language_notice=False,
)

st.markdown(f"""
<div style="background:linear-gradient(135deg,#0a1628 0%,#07090f 50%,#150800 100%);
    border-bottom:1px solid rgba(217,119,6,0.3);padding:32px 28px 24px;
    border-radius:0 0 20px 20px;margin-bottom:24px">
  <div style="display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:16px">
    <div style="display:flex;align-items:center;gap:18px">
      <div style="font-size:60px;line-height:1">🇻🇪</div>
      <div>
        <div style="font-family:'Playfair Display',serif;font-size:2.6rem;font-weight:900;color:#fef9ef;line-height:1.1;letter-spacing:-0.02em">
          Progreso<span style="color:#d97706">Venezuela</span><span style="color:#475569;font-size:1.2rem">.com</span>
        </div>
        <div style="font-size:16px;color:#d97706;font-weight:700;letter-spacing:0.06em;margin-top:4px">
          {SITE['tagline'].upper()}
        </div>
        <div style="font-size:14px;color:#64748b;margin-top:4px">
          Noticias · OFAC · Embajada · Comercio · Inmuebles · Viajes · Remesas · {SITE_LAST_UPDATED}
        </div>
      </div>
    </div>
    <div style="display:flex;flex-wrap:wrap;gap:10px">
      <span style="font-size:12px;color:#34d399;background:rgba(52,211,153,0.08);border:1px solid rgba(52,211,153,0.2);padding:6px 14px;border-radius:20px;font-weight:700">● EN LÍNEA</span>
      <span style="font-size:12px;color:#fbbf24;background:rgba(251,191,36,0.1);border:1px solid rgba(251,191,36,0.3);padding:6px 14px;border-radius:20px;font-weight:700">💸 BCV: Bs. {EXCHANGE_RATES['bcv_usd']:,.2f}</span>
      <span style="font-size:12px;color:#60a5fa;background:rgba(96,165,250,0.08);border:1px solid rgba(96,165,250,0.2);padding:6px 14px;border-radius:20px;font-weight:700">🏛️ COBERTURA CONSULAR</span>
    </div>
  </div>
  <div style="margin-top:20px;padding:12px 18px;background:rgba(185,28,28,0.15);border:1px solid rgba(239,68,68,0.25);border-radius:14px">
    <span style="font-size:15px;color:#fca5a5;font-weight:700">⚠️ Nota editorial: </span>
    <span style="font-size:14px;color:rgba(252,165,165,0.85)">
      Esta versión del portal funciona bien como sitio informativo, pero varias cifras y noticias siguen siendo manuales.
      Para producción conviene conectar fuentes reales o un panel interno de actualización.
    </span>
  </div>
</div>
""", unsafe_allow_html=True)

st.markdown("### 🇻🇪 Resumen del Portal")
c1, c2, c3, c4 = st.columns(4)
resumen = [
    ("card-green", "Remesas", f"Bs. {EXCHANGE_RATES['bcv_usd']:,.2f}", "Tasa BCV visible", "Actualizable desde config.py"),
    ("card-gold", "Comercio", "OFAC", "Licencias y sectores", "Útil para empresarios"),
    ("card-blue", "Embajada", "EE.UU.", "Recursos y enlaces", "Orientado a la diáspora"),
    ("card-purple", "Inmuebles", "Listados", "Venta y alquiler", "Preparado para migrar a DB"),
]
for col, (css, label, value, line1, line2) in zip([c1, c2, c3, c4], resumen):
    with col:
        st.markdown(
            f"""
            <div class="{css}" style="text-align:center;padding:24px 16px">
              <div style="font-size:12px;color:#64748b;text-transform:uppercase;letter-spacing:1.5px;margin-bottom:8px">{label}</div>
              <div style="font-size:1.7rem;font-weight:900;color:#fef9ef;margin:6px 0">{value}</div>
              <div style="font-size:13px;font-weight:700;color:#d97706;margin-bottom:4px">{line1}</div>
              <div style="font-size:12px;color:#475569">{line2}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown('---')

left, right = st.columns([3, 2])
with left:
    st.markdown('#### 🔥 Qué ofrece ProgresoVenezuela')
    bullets = [
        'Noticias y contexto para venezolanos dentro y fuera del país.',
        'Sección OFAC enfocada en comercio, energía, banca y cumplimiento.',
        'Embajada, viajes, remesas y enlaces útiles en un solo lugar.',
        'Espacio comercial para productos, servicios y publicidad.',
        'Sección inmobiliaria lista para crecer con base de datos real.',
    ]
    for item in bullets:
        st.markdown(
            f"<div style='background:rgba(12,17,32,0.9);border:1px solid #1e2d4a;border-radius:14px;padding:16px;margin-bottom:10px'>{item}</div>",
            unsafe_allow_html=True,
        )

with right:
    st.markdown('#### 🛠️ Mejoras aplicadas')
    mejoras = [
        'Layout compartido para todas las páginas.',
        'Branding, tasas y afiliados centralizados.',
        'Guardado local movido a /data para mejor orden.',
        'README nuevo para despliegue y dominio propio.',
        'Proyecto listo para migrar a hosting con SSL.',
    ]
    for item in mejoras:
        st.markdown(
            f"<div style='display:flex;align-items:center;gap:10px;margin-bottom:10px'><span style='color:#34d399'>●</span><span style='color:#94a3b8'>{item}</span></div>",
            unsafe_allow_html=True,
        )

st.markdown('---')
st.markdown('#### 💡 Recomendación técnica')
st.markdown(
    """
    <div class="card-gold" style="padding:20px">
      <p>
        Si tu meta es tener <strong>progresovenezuela.com</strong> como un portal real y creíble,
        esta base en Streamlit es válida para lanzar rápido. Pero para SEO fuerte, formularios más sólidos,
        panel editorial y mejor control de contenido, el siguiente paso ideal sería migrar luego a una web más tradicional
        o dejar Streamlit detrás de un subdominio interno y usar una portada pública más optimizada.
      </p>
    </div>
    """,
    unsafe_allow_html=True,
)

render_footer()
