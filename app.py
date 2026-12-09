# --------------------
# Author : Serge Zaugg
# Description : Main streamlit entry point
# run locally : streamlit run stmain.py
# --------------------

from pathlib import Path
import pickle
import os
import json

import pandas as pd
import streamlit as st
from streamlit import session_state as ss

from config.config import FLUNET_DATA_URL
from flunet_cached import download_flunet_data, prepare_flunet_data

download_flunet_data = st.cache_data(download_flunet_data)
prepare_flunet_data = st.cache_data(prepare_flunet_data)

DEPLOY_MODE = os.getenv("DEPLOY_MODE", "streamlit")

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
# beta info top-left, v&deployment & (c) info bottom-left, logo
st.html("""<div class="beta-info">BETA</div>""")
st.html(f"""<div class="app-label">v1.2.0-β ◇ depl-{DEPLOY_MODE}<br>© 2026 Serge Zaugg</div>""")
st.markdown(
    """<div class="app-title">Global Influenza Monitor</div>""", unsafe_allow_html=True
)
st.logo(
    image="pics/z_logo_lavender.png", size="large", link="https://github.com/sergezaugg"
)
pd.set_option("display.max_rows", 500)

# ------------------------------
# prepare data once on session startup
# Functions cached across sessions for the lifetime of the running app.
# Cache of download_flunet_data() cleared on 'refresh', triggering re-run of data prep
if "df_data" not in ss:


    # param_li = {
    #     # (1) advanced pre-processing (slope / percent change)
    #     "time_range_trace_ma": 40,  # 15
    #     "time_range_stats_ma": 6,  #  6,
    #     "ma_n_min": 3,  # 3, # min n to compute slope
    #     "ma_bin_size": 3,  # 4
    #     "ma_degree": 1,
    #     # (2) advanced pre-processing (burden / above Baseline)
    #     "time_range_basli_bl": 52 * 4,
    #     "time_range_trace_bl": 40,
    #     "time_range_stats_bl": 6,
    #     "bl_n_min": 3,  # min n to compute burden
    #     "quantile_val": 0.50,  # 0.65 # originally 0.65
    #     "mad_factor": 0.5,
    #     "tol_thld": 10,  # 10
    #     "na_thld": 0.40,  # tolerance for prop NAs
    # }

    config_file = os.getenv("PARAM_CONFIG", "config/params.json")

    with open(config_file, encoding="utf-8") as f:
        param_li = json.load(f)



    ss.param_li = param_li

    # ------------------------------
    # initialize session state (constant values)
    # ss.max_countries_in_plots = 20
    # ss.top_n = 5  # how much to show in 'top' pages
    # ss.nw_global = 6

    # (1) advanced pre-processing (slope / percent change)
    # ss.nw_ma = param_li["time_range_trace_ma"]
    # ss.nw_slo = param_li["time_range_stats_ma"]
    # ss.ma_bin_size = param_li["ma_bin_size"]
    # ss.ma_degree = param_li["ma_degree"]

    # (2) advanced pre-processing (burden / above Baseline)
    # ss.time_range_basli = param_li["time_range_basli_bl"]
    # ss.time_range_trace = param_li["time_range_trace_bl"]
    # ss.time_range_stats = param_li["time_range_stats_bl"]
    # ss.quantile_val = param_li["quantile_val"]
    # ss.mad_factor = param_li["mad_factor"]
    # ss.tol_thld = param_li["tol_thld"]
    # ss.na_thld = param_li["na_thld"]

    # ------------------------------


    # classic streamlit deploy : download and pre-process 
    if DEPLOY_MODE == "streamlit":
        df_dat_tmp, ts_download_tmp, sha256_download_tmp, dl_status_tmp = download_flunet_data(FLUNET_DATA_URL=FLUNET_DATA_URL)
        prep_li = prepare_flunet_data(df_dat_tmp, param_li, ts_download_tmp, sha256_download_tmp, dl_status_tmp)
    # Docker deploy : get prepared data from docker volume
    elif DEPLOY_MODE == "docker":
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
    ss.ts_today        = prep_li["ts_download"]
    ss.ts_download     = prep_li["ts_download"]
    ss.sha256_download = prep_li["sha256_download"]
    ss.dl_status       = prep_li["dl_status"]

    # quick fix 
    # prep_li["df_data"].shape
    prep_li["df_data"] = prep_li["df_data"].dropna(subset=["COUNTRY"]) # .copy()
    # prep_li["df_data"].shape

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

    # ------------------------------
    # put data-dependent values into ss
    # if "ts_latest_data" not in ss:
    #     ss.ts_latest_data = ss.df_data["ISO_WEEKSTARTDATE"].max()
    # if "date_range_dt" not in ss:
    #     ss.date_range_dt = [
    #         ss.df_data["ISO_WEEKSTARTDATE"].min().date(),
    #         ss.df_data["ISO_WEEKSTARTDATE"].max().date(),
    #     ]
    # if "top3_weeks" not in ss:
    #     ss.top3_weeks = (
    #         ss.df_data["ISO_WEEKSTARTDATE"]
    #         .drop_duplicates()
    #         .sort_values(ascending=False)
    #         .head(3)
    #     )
    # if "delays_days" not in ss:
    #     ss.delays_days = ((ss.ts_today - ss.top3_weeks).dt.days).tolist()
    # if "WHOREGION_levels" not in ss:
    #     ss.WHOREGION_levels = ss.df_data["WHOREGION"].unique()
    # if "FLUSEASON_levels" not in ss:
    #     ss.FLUSEASON_levels = ss.df_data["FLUSEASON"].unique()
    # if "ITZ_levels" not in ss:
    #     ss.ITZ_levels = ss.df_data["ITZ"].unique().tolist()
    if "ALL_COUNTRIES" not in ss:
        ss.ALL_COUNTRIES = ss.df_data["COUNTRY"].unique()

    # ------------------------------
    # set widget defaults here if really needed here!
    ss.setdefault("k_who_06", ["CHE", "ESP"])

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
