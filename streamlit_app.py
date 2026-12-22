"""Montavel AG · Portfolio cockpit (Group 6) as a Streamlit app.

Reads ONLY data.xlsx for the numbers, puts every sheet into the cockpit page (cockpit_template.html) and shows it.
After a new data drop: run the notebook, replace data.xlsx here, and the cockpit follows.
The pictures, videos and the 3D viewer come from the folder assets.
"""
import base64
import datetime as dt
import hashlib
import json
from pathlib import Path

import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

HERE = Path(__file__).parent
DATA = HERE / "data.xlsx"
ASSETS = HERE / "assets"
MEDIA = {"office_video": ("office_drone.mp4", "video/mp4"), "chalet_video": ("chalet_drone.mp4", "video/mp4"),
         "office_poster": ("office_poster.jpg", "image/jpeg"), "chalet_poster": ("chalet_poster.jpg", "image/jpeg"),
         "office_blueprint": ("blueprint_office.jpg", "image/jpeg"), "chalet_blueprint": ("blueprint_chalet.jpg", "image/jpeg")}

st.set_page_config(page_title="Montavel AG · Portfolio cockpit", layout="wide")


def as_text(value):
    """Safe to put inside a <script> tag."""
    return json.dumps(value, ensure_ascii=False).replace("<", "\\u003c")


def data_uri(name, mime):
    return f"data:{mime};base64," + base64.b64encode((ASSETS / name).read_bytes()).decode()


@st.cache_data(show_spinner="Reading data.xlsx and building the cockpit")
def cockpit_page(version):
    """The whole cockpit as one HTML page. Built again whenever data.xlsx or the page template changes."""
    # every sheet of data.xlsx becomes a list of rows, dates as text, empty cells as null
    sheets = pd.read_excel(DATA, sheet_name=None)
    db = {name: json.loads(table.to_json(orient="records", date_format="iso")) for name, table in sheets.items()}
    assets = {key: data_uri(name, mime) for key, (name, mime) in MEDIA.items()}
    viewer = (ASSETS / "Montavel_Interiors_and_Floor_Plans.html").read_text(encoding="utf-8")
    three = {"three": (ASSETS / "three.module.min.js").read_text(encoding="utf-8"),      # 3D library (three.js, MIT licence)
             "orbit": (ASSETS / "OrbitControls.js").read_text(encoding="utf-8")}
    page = (HERE / "cockpit_template.html").read_text(encoding="utf-8")
    page = page.replace("build_cockpit_html.py reads data.xlsx and writes this page.", "The Streamlit app reads data.xlsx and draws this page.")
    page = page.replace("and a script writes this page from data.xlsx", "and the Streamlit app draws this page from data.xlsx")
    page = page.replace("{{DB}}", as_text(db)).replace("{{BUILT}}", dt.datetime.now().strftime("%d.%m.%Y, %H:%M")).replace("{{THREE}}", as_text(three))
    page = page.replace("{{ASSETS}}", as_text(assets)).replace("{{VIEWER_SRC}}", "")
    return page.replace("{{VIEWER}}", as_text(viewer))


# the cockpit fills the whole window: no Streamlit header, no padding, white background in light and dark mode
st.markdown("""<style>
  [data-testid="stHeader"] { display: none; }
  .stApp { background: #ffffff; }
  [data-testid="stMain"] { overflow: hidden; }
  [data-testid="stMainBlockContainer"] { padding: 0; max-width: 100%; }
  iframe[data-testid="stIFrame"] { position: fixed; top: 0; left: 0; width: 100vw !important; height: 100vh !important; border: 0; z-index: 10; background: #ffffff; }
</style>""", unsafe_allow_html=True)
version = hashlib.md5(DATA.read_bytes() + (HERE / "cockpit_template.html").read_bytes()).hexdigest()   # new data or new page -> new build
page = cockpit_page(version)
if hasattr(st, "iframe"):      # newer Streamlit: st.iframe replaces components.html
    st.iframe(page, height=900)
else:
    components.html(page, height=900, scrolling=True)
