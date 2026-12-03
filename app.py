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
from io import BytesIO
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components
from PIL import Image, ImageOps

ROOT = Path(__file__).parent
ASSETS = ROOT / "assets"
ICONS = ASSETS / "icons"   # fotos de perfil: se achican antes de incrustarlas
ICON_SIZE = 160            # px; se muestran a ~40px, así se ven nítidas en pantallas retina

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


def asset_files():
    """Todos los archivos dentro de assets/, incluyendo subcarpetas."""
    return [p for p in ASSETS.rglob("*") if p.is_file()]


def encode(path: Path):
    """Devuelve (tipo, bytes) del archivo. Las fotos de assets/icons se
    convierten en miniaturas para que la página no pese varios MB."""
    if ICONS in path.parents and path.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"}:
        with Image.open(path) as im:
            im = ImageOps.exif_transpose(im).convert("RGB")
            im.thumbnail((ICON_SIZE, ICON_SIZE))
            buf = BytesIO()
            im.save(buf, "JPEG", quality=85)
        return "image/jpeg", buf.getvalue()
    mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    return mime, path.read_bytes()


@st.cache_data
def build_page(version: float) -> str:
    """Lee index.html e incrusta cada archivo de assets/ que use."""
    html = (ROOT / "index.html").read_text(encoding="utf-8")

    # Las rutas más largas primero, para que ninguna se reemplace a
    # medias dentro de otra.
    files = sorted(asset_files(), key=lambda p: -len(p.relative_to(ROOT).as_posix()))
    for path in files:
        ref = path.relative_to(ROOT).as_posix()   # p. ej. "assets/icons/dog.jpg"
        if ref not in html:
            continue
        mime, data = encode(path)
        html = html.replace(ref, f"data:{mime};base64,{base64.b64encode(data).decode('ascii')}")
    return html


# La fecha de modificación hace que el caché se renueve al editar archivos.
version = max(p.stat().st_mtime for p in [ROOT / "index.html", *asset_files()])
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