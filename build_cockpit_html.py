"""build_cockpit_html.py - writes the cockpit as one HTML file that works offline (Montavel_Cockpit.html).

Same page and same data as the Streamlit app: reads ONLY data.xlsx for the numbers.
    python build_cockpit_html.py
"""
import base64
import datetime as dt
import json
from pathlib import Path

import pandas as pd

HERE = Path(__file__).parent
ASSETS = HERE / "assets"
MEDIA = {"office_video": ("office_drone.mp4", "video/mp4"), "chalet_video": ("chalet_drone.mp4", "video/mp4"),
         "office_poster": ("office_poster.jpg", "image/jpeg"), "chalet_poster": ("chalet_poster.jpg", "image/jpeg"),
         "office_blueprint": ("blueprint_office.jpg", "image/jpeg"), "chalet_blueprint": ("blueprint_chalet.jpg", "image/jpeg")}


def as_text(value):
    return json.dumps(value, ensure_ascii=False).replace("<", "\\u003c")


def data_uri(name, mime):
    return f"data:{mime};base64," + base64.b64encode((ASSETS / name).read_bytes()).decode()


sheets = pd.read_excel(HERE / "data.xlsx", sheet_name=None)
db = {name: json.loads(table.to_json(orient="records", date_format="iso")) for name, table in sheets.items()}
page = (HERE / "cockpit_template.html").read_text(encoding="utf-8")
page = page.replace("{{DB}}", as_text(db)).replace("{{BUILT}}", dt.datetime.now().strftime("%d.%m.%Y, %H:%M"))
page = page.replace("{{ASSETS}}", as_text({k: data_uri(n, m) for k, (n, m) in MEDIA.items()})).replace("{{VIEWER_SRC}}", "")
page = page.replace("{{THREE}}", as_text({"three": (ASSETS / "three.module.min.js").read_text(encoding="utf-8"),
                                          "orbit": (ASSETS / "OrbitControls.js").read_text(encoding="utf-8")}))
page = page.replace("{{VIEWER}}", as_text((ASSETS / "Montavel_Interiors_and_Floor_Plans.html").read_text(encoding="utf-8")))
(HERE / "Montavel_Cockpit.html").write_text(page, encoding="utf-8")
print("written Montavel_Cockpit.html")
