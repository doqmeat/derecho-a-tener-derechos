"""
Derechos · Son tuyos. Defiéndelos.

Sirve index.html como una página de pantalla completa en Streamlit.

Streamlit muestra el HTML dentro de un iframe que no puede leer la
carpeta assets/, así que antes de mostrarlo cada ruta "assets/..."
se reemplaza por la imagen o fuente incrustada (data URI).
"""
import base64
import json
import re
import mimetypes
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

ROOT = Path(__file__).parent
ASSETS = ROOT / "assets"

mimetypes.add_type("font/woff", ".woff")
mimetypes.add_type("font/woff2", ".woff2")
mimetypes.add_type("font/ttf", ".ttf")

st.set_page_config(
    page_title="Derechos · Son tuyos. Defiéndelos.",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Quita el menú, el header, los márgenes de Streamlit y hace que la
# página ocupe toda la pantalla del teléfono.
st.markdown(
    """
    <style>
      header[data-testid="stHeader"], [data-testid="stToolbar"],
      [data-testid="stDecoration"], [data-testid="stStatusWidget"],
      #MainMenu, footer { display: none !important; }

      html, body, .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
        background: #111 !important;
        overflow: hidden !important;
      }
      .block-container, [data-testid="stMainBlockContainer"] {
        padding: 0 !important;
        max-width: 100% !important;
      }
      [data-testid="stVerticalBlock"] { gap: 0 !important; }
      [data-testid="stElementContainer"]:has(style) { display: none !important; }

      iframe {
        position: fixed !important;
        inset: 0 !important;
        width: 100vw !important;
        height: 100vh !important;
        height: 100dvh !important;
        border: 0 !important;
        display: block;
      }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data
def build_page(version: float) -> str:
    """Lee index.html e incrusta cada archivo de assets/ que use."""
    html = (ROOT / "index.html").read_text(encoding="utf-8")

    # Los nombres más largos primero, para que ningún nombre se
    # reemplace a medias dentro de otro.
    for path in sorted(ASSETS.iterdir(), key=lambda p: -len(p.name)):
        ref = f"assets/{path.name}"
        if not path.is_file() or ref not in html:
            continue
        mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
        data = base64.b64encode(path.read_bytes()).decode("ascii")
        html = html.replace(ref, f"data:{mime};base64,{data}")
    return html


# La fecha de modificación hace que el caché se renueve al editar archivos.
version = max(p.stat().st_mtime for p in [ROOT / "index.html", *ASSETS.iterdir()])
page = build_page(version)

# Enlaces compartidos: ?derecho=educacion abre esa sección.
derecho = st.query_params.get("derecho", "")
if re.fullmatch(r"[a-z]{1,30}", derecho or ""):
    page = page.replace(
        "const START_DERECHO = null;",
        f"const START_DERECHO = {json.dumps(derecho)};",
        1,
    )

components.html(page, height=900, scrolling=False)