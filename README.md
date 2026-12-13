# Montavel AG · Portfolio cockpit

Streamlit app of Group 6 (HSG, Data-Driven Real Estate). It shows the cockpit of Montavel AG:
Portfolio, Building, Unit, 3D and floor plans, and where the data comes from.

- `streamlit_app.py` reads `data.xlsx` and draws the cockpit page from `cockpit_template.html`
- `data.xlsx` is written by the notebook `Montavel_C3_database.ipynb` (data as of 30.11.2026)
- `assets/` holds the 3D viewer, the two drone videos and the floor plan sheets

Run it on your own computer: `pip install -r requirements.txt`, then `python -m streamlit run streamlit_app.py`.
