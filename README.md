# Montavel AG · Family portfolio cockpit

Streamlit app of Group 6 (HSG, Data-Driven Real Estate). It starts from the board's question, how the office and the six chalets perform together, and goes down from there:
Family portfolio (with the levers), Goals per asset, Building, Unit, Who uses it (board, asset manager, facility manager), 3D and floor plans, and where the data comes from.

- `streamlit_app.py` reads `data.xlsx` and draws the cockpit page from `cockpit_template.html`
- `data.xlsx` is written by the notebooks 01 → 04 (data as of 30.11.2026). The scenarios (stabilised chalet income, levers) are sheets in it too
- `build_cockpit_html.py` writes the same cockpit as one offline file, `Montavel_Cockpit.html`
- `assets/` holds the 3D viewer, the two drone videos and the floor plan sheets

Run it on your own computer: `pip install -r requirements.txt`, then `python -m streamlit run streamlit_app.py`.
