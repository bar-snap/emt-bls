
# EMT Branching Scenario — BLS (Streamlit)

A free, web-accessible BLS EMT training scenario. Wrong or right choices both advance the case; outcomes and vitals change based on decisions.

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```
Your browser will open to the app.

## Deploy free on Streamlit Community Cloud
1. Push these files to a public GitHub repo (e.g., `emt-bls-scenario`).
2. Go to https://share.streamlit.io/ and create a new app.
3. Select your repo and set **Main file path** to `app.py`.
4. Click **Deploy**.

## Scenario
- BLS-only: no monitor/12-lead.
- ALS ETA ~ 30 min; hospital ~ 8 min away.
- Teaching goals: avoid nitro with low SBP, give aspirin appropriately, oxygen only if indicated, rapid transport.

## Editing questions
Everything lives inside the `SCENARIO` dict in `app.py`. Duplicate nodes or change text/effects/next keys to add branches.
