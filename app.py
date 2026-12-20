# --------------------
# Author : Serge Zaugg
# Description : Main streamlit entry point
# run locally : streamlit run stmain.py
# --------------------

from pathlib import Path
import pickle
import os
import json

import numpy as np
import pandas as pd
import streamlit as st
from streamlit import session_state as ss

from config.config import FLUNET_DATA_URL
from flunet_cached import download_flunet_data, prepare_flunet_data

download_flunet_data = st.cache_data(download_flunet_data)
prepare_flunet_data = st.cache_data(prepare_flunet_data)

DEPLOY_MODE = os.getenv("DEPLOY_MODE", "direct")

# ------------------------------
# prepare app
st.set_page_config(
    layout="wide",
    initial_sidebar_state="expanded",
    page_title="Global Influenza Monitor",
    page_icon="pics/z_logo_lavender.png",
)

# load styles
css = Path("styles/styles.css").read_text(encoding="utf-8")
st.html(f"<style>{css}</style>")
st.html(f"""<div class="app-label">v1.2.7 ◇ depl-{DEPLOY_MODE}<br>© 2026 Serge Zaugg</div>""")
st.markdown("""<div class="app-title">Global Influenza Monitor</div>""", unsafe_allow_html=True)
st.logo(image="pics/z_logo_lavender.png", size="large", link="https://github.com/sergezaugg")
pd.set_option("display.max_rows", 500)

# ------------------------------
# prepare data once on session startup
# Functions cached across sessions for the lifetime of the running app.
# Cache of download_flunet_data() cleared on 'refresh', triggering re-run of data prep
if "df_data" not in ss:

    # classic streamlit deploy : download and pre-process 
    if DEPLOY_MODE == "direct":
        config_file = os.getenv("PARAM_CONFIG", "config/params.json")
        with open(config_file, encoding="utf-8") as f:
            param_li = json.load(f)
        df_dat_tmp, ts_download_tmp, sha256_download_tmp, dl_status_tmp = download_flunet_data(FLUNET_DATA_URL=FLUNET_DATA_URL)
        prep_li = prepare_flunet_data(df_dat_tmp, param_li, ts_download_tmp, sha256_download_tmp, dl_status_tmp)
    # Docker deploy : get prepared data from docker volume
    elif DEPLOY_MODE == "data-service":
        # DATA_DIR = Path("D:/data")
        DATA_DIR = Path("/data")
        files = sorted(DATA_DIR.glob("flunet_data*.pkl"))
        if not files:
            raise FileNotFoundError("No FluNet data files found")
        latest_file = files[-1]
        with open(latest_file, "rb") as f:
            prep_li = pickle.load(f)
    else:
        raise ValueError(f"Unknown DEPLOY_MODE: {DEPLOY_MODE}")

    # prep_li.keys()
    ss.preproc_par     = prep_li["par_named"]
    ss.ts_today        = prep_li["ts_download"]
    ss.ts_download     = prep_li["ts_download"]
    ss.sha256_download = prep_li["sha256_download"]
    ss.dl_status       = prep_li["dl_status"]

    # quick fix 
    prep_li["df_data"] = prep_li["df_data"].dropna(subset=["COUNTRY"]) 

    # ----------------------------------
    # initialize data dependent objects in ss
    ss.df_data = prep_li["df_data"]
    # (1) advanced pre-processing (Slope)
    ss.df_trace_ma = prep_li["df_trace_ma"]
    ss.trace_x_range_ma = prep_li["trace_x_range_ma"]
    ss.stats_x_range_ma = prep_li["stats_x_range_ma"]
    ss.df_trace_bl = prep_li["df_trace_bl"]
    ss.trace_x_range_bl = prep_li["trace_x_range_bl"]
    ss.stats_x_range_bl = prep_li["stats_x_range_bl"]
    # (3) combine bl and slope summaries
    ss.df_metri_bl = prep_li["df_metri_bl"]
    ss.df_metri_ma = prep_li["df_metri_ma"]
    # if "ALL_COUNTRIES" not in ss:
    ss.ALL_COUNTRIES = ss.df_data["COUNTRY"].unique()

    # ------------------------------
    # set widget defaults here if really needed here!
    ss.setdefault("k_who_06", ["CHE", "ESP"])

    # select index of coutry with highest trend
    max_row = ss.df_metri_ma.loc[ss.df_metri_ma["PERC_CHANGE"].idxmax()]
    max_trend_cntr = max_row[['COUNTRY']].item()
    ss.start_index = int(np.where(ss.ALL_COUNTRIES == max_trend_cntr)[0][0])


# Protect widget keys from being deleted (for multi-page consistency across clicks)
# official docu Option 4: Interrupt the widget clean-up process
for key in list(st.session_state.keys()):
    if not key.startswith("k_b_"):  # exclude buttons who cannot be statefull by def
        st.session_state[key] = st.session_state[key]

# debug
# st.write(ss.df_trace_bl)

# ------------------------------
# build app's visible  frontend
with st.sidebar:
    # st.markdown(f"""## :primary[**Global Influenza Monitor**] """)
    st.markdown(
        """
    <div style="line-height: 1.3; margin-bottom: 0.9em;">
        <div>Data Hash: <code style="color:#C4B5FD">{}</code></div>
        <div>Downloaded: <code style="color:#C4B5FD">{}</code></div>
        <div>Reference date: <code style="color:#C4B5FD">{}</code></div>
    </div>
    """.format(
            ss.sha256_download[:12],
            ss.ts_download.strftime("%Y-%m-%d %H:%M"),
            ss.ts_today.strftime("%Y-%m-%d"),
        ),
        unsafe_allow_html=True,
    )
    st.caption(ss.dl_status)
    st.divider()

# make navigation
p05 = st.Page(
    "pages/page_landing.py", title="Flu Monitor", visibility="visible", default=True
)
p10 = st.Page("pages/page_info.py", title="About", visibility="visible")
p11 = st.Page("pages/page_disclaimer.py", title="Disclaimer", visibility="visible")
p12 = st.Page("pages/page_refresh.py", title="Maintenance", visibility="visible")

pg = st.navigation([p05, p10, p11, p12], position="sidebar")

pg.run()
