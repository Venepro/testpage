import os
from pathlib import Path
from urllib.parse import quote_plus

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / 'data'
DATA_DIR.mkdir(exist_ok=True)

SITE = {
    'name': os.getenv('PV_SITE_NAME', 'ProgresoVenezuela'),
    'domain': os.getenv('PV_DOMAIN', 'progresovenezuela.com'),
    'tagline': os.getenv('PV_TAGLINE', 'Tu Portal al Progreso de Venezuela'),
    'email': os.getenv('PV_EMAIL', 'info@progresovenezuela.com'),
    'phone': os.getenv('PV_PHONE', '+1 (305) 000-0000'),
    'city': os.getenv('PV_CITY', 'Miami, Florida, EE.UU.'),
    'whatsapp': os.getenv('PV_WHATSAPP', 'https://wa.me/13050000000'),
    'instagram': os.getenv('PV_INSTAGRAM', '@progresovenezuela'),
    'twitter': os.getenv('PV_TWITTER', '@progresoVE'),
}

AFFILIATE = {
    'amazon_tag': os.getenv('PV_AMAZON_TAG', 'progresovenezuela-20'),
    'booking_aid': os.getenv('PV_BOOKING_AID', 'xxxxxxx'),
    'kayak_id': os.getenv('PV_KAYAK_ID', 'progresovenezuela'),
    'expedia_aid': os.getenv('PV_EXPEDIA_AID', 'progresovenezuela'),
    'hotels_aid': os.getenv('PV_HOTELS_AID', 'progresovenezuela'),
}

EXCHANGE_RATES = {
    'bcv_usd': float(os.getenv('PV_BCV_USD', '481.22')),
    'parallel_usd': float(os.getenv('PV_PARALLEL_USD', '490.50')),
    'bcv_eur': float(os.getenv('PV_BCV_EUR', '568.52')),
    'cucuta_usd': float(os.getenv('PV_CUCUTA_USD', '655.00')),
    'date_label': os.getenv('PV_RATES_DATE', 'Lunes, 20 de Abril de 2026'),
}

SITE_LAST_UPDATED = os.getenv('PV_LAST_UPDATED', '20 de Abril de 2026')


def amazon_url(keywords: str) -> str:
    return f"https://www.amazon.com/s?k={quote_plus(keywords)}&tag={AFFILIATE['amazon_tag']}"


def booking_url(destination: str) -> str:
    return (
        'https://www.booking.com/searchresults.html?'
        f"ss={quote_plus(destination)}&aid={AFFILIATE['booking_aid']}"
    )


def kayak_flights(origin: str, dest: str) -> str:
    return f'https://www.kayak.com/flights/{origin}-{dest}'


def expedia_hotel(city: str) -> str:
    return f"https://www.expedia.com/Hotel-Search?destination={quote_plus(city)}"


GLOBAL_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;800;900&family=Nunito:wght@400;600;700;800&display=swap');

html, body, [class*='css'] { font-family: 'Nunito', sans-serif !important; background-color: #07090f; color: #e8edf5; font-size: 16px; line-height: 1.7; }
.stApp { background-color: #07090f; }
h1 { font-family: 'Playfair Display', serif !important; font-size: 2.4rem !important; color: #fef9ef !important; }
h2 { font-family: 'Playfair Display', serif !important; font-size: 1.9rem !important; color: #fef9ef !important; }
h3 { font-family: 'Playfair Display', serif !important; font-size: 1.5rem !important; color: #fef9ef !important; }
h4 { font-family: 'Playfair Display', serif !important; font-size: 1.2rem !important; color: #fcd34d !important; }
p  { font-size: 15px !important; line-height: 1.75 !important; color: #cbd5e1; }

.stTabs [data-baseweb='tab-list'] { background:rgba(10,14,26,0.97); border:1px solid #1e2d4a; border-radius:16px; padding:6px; gap:4px; overflow-x:auto; flex-wrap:nowrap; }
.stTabs [data-baseweb='tab'] { background:transparent; color:#64748b; border-radius:12px; font-weight:700; font-size:14px; white-space:nowrap; padding:10px 20px; }
.stTabs [aria-selected='true'] { background:linear-gradient(135deg,#b45309,#d97706) !important; color:#fef9ef !important; }

.card        { background:rgba(12,17,32,0.95); border:1px solid #1e2d4a; border-radius:18px; padding:22px; margin-bottom:16px; }
.card-gold   { background:linear-gradient(135deg,rgba(180,83,9,0.22),rgba(10,14,26,0.98)); border:1px solid rgba(217,119,6,0.45); border-radius:18px; padding:22px; margin-bottom:16px; }
.card-green  { background:linear-gradient(135deg,rgba(5,150,105,0.18),rgba(10,14,26,0.98)); border:1px solid rgba(16,185,129,0.35); border-radius:18px; padding:22px; margin-bottom:16px; }
.card-blue   { background:linear-gradient(135deg,rgba(29,78,216,0.18),rgba(10,14,26,0.98)); border:1px solid rgba(59,130,246,0.35); border-radius:18px; padding:22px; margin-bottom:16px; }
.card-red    { background:linear-gradient(135deg,rgba(185,28,28,0.18),rgba(10,14,26,0.98)); border:1px solid rgba(239,68,68,0.35); border-radius:18px; padding:22px; margin-bottom:16px; }
.card-purple { background:linear-gradient(135deg,rgba(109,40,217,0.18),rgba(10,14,26,0.98)); border:1px solid rgba(139,92,246,0.35); border-radius:18px; padding:22px; margin-bottom:16px; }

.stExpander { background:rgba(12,17,32,0.95) !important; border:1px solid #1e2d4a !important; border-radius:16px !important; }
details summary { color:#cbd5e1 !important; font-size:15px !important; font-weight:600 !important; }
.stTextInput > div > div, .stTextArea > div > div, .stSelectbox > div > div, .stNumberInput > div > div > input { background:#0d1421 !important; border:1px solid #1e2d4a !important; color:#e8edf5 !important; border-radius:12px !important; }
.stMultiSelect > div > div { background:#0d1421 !important; border:1px solid #1e2d4a !important; color:#e8edf5 !important; border-radius:12px !important; }
.stLinkButton a  { border-radius:12px !important; font-weight:700 !important; font-size:14px !important; padding:10px 18px !important; }
.stButton button, .stFormSubmitButton button { border-radius:12px !important; font-weight:700 !important; font-size:14px !important; background:linear-gradient(135deg,#b45309,#d97706) !important; color:#fff !important; border:none !important; }
hr { border-color:#1e2d4a !important; margin:28px 0 !important; }
.alert-red { background:rgba(185,28,28,0.15); border:1px solid rgba(239,68,68,0.3); border-radius:14px; padding:14px 18px; margin-bottom:16px; }
.lang-notice { background:rgba(251,191,36,0.1); border:1px solid rgba(251,191,36,0.4); border-radius:12px; padding:12px 18px; font-size:14px; color:#fbbf24; margin-bottom:16px; }
.small-muted { color:#64748b; font-size:13px; }
</style>
"""

AVISO_IDIOMA = """
<div class='lang-notice'>
  🌐 <strong>Aviso de Idioma:</strong> ProgresoVenezuela.com está en español.
  Muchos enlaces externos (tiendas, aerolíneas, documentos del gobierno de EE.UU.)
  están en <strong>inglés</strong>. Usa el traductor de tu navegador si lo necesitas.
</div>
"""
