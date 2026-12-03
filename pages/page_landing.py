#--------------------             
# Author : Serge Zaugg
# Description : 
#--------------------

from streamlit import session_state as ss
import plotly.express as px
import numpy as np 
import pandas as pd
import streamlit as st
from src.utils_plots import make_bar_plot_pages_10_13, make_geo_map
from src.utils_pages import prep_fo_map
from src.utils_pages import prep_for_metric_boxes
from src.utils_plots import make_metric_items_slope,    make_mini_trace_slope
from src.utils_plots import make_metric_items_baseline, make_mini_trace_baseline


rowheight = 150 # metrics and mini-maps

with st.sidebar:
    source_options = ["COMBINED", "SENTINEL", "NONSENTINEL", "NOTDEFINED", ]
    sel_source = st.radio("Data Source", options=source_options, index=0, key="k_p13_01")
    all_recent_dates = pd.Series(ss.df_metri_merged["ISO_WEEKSTARTDATE"].unique()).sort_values()
    li_colormaps = ["Bluered", "Viridis", "Plasma", "Balance", "RdYlGn_r", "Reds"]
    # sel_colormap_age = st.selectbox("Colormap Age", options = li_colormaps, index=1, key="k_p13_03a", placeholder="select ...")
    # sel_colormap_bl = st.selectbox("Colormap Burden", options = li_colormaps, index=1, key="k_p13_03b", placeholder="select ...")
    # sel_colormap_ma = st.selectbox("Colormap Trend", options = li_colormaps, index=1, key="k_p13_03c", placeholder="select ...")

# prepare BURDEN
df_metri_bl = ss.df_metri_merged
# quick fix - supress stats if N was too small
df_metri_bl.loc[df_metri_bl["N_VALID"] < 3, "REL_BURDEN"] = pd.NA
out_li_bl = prep_fo_map(df_metri_bl)
df_dat_map_bl = out_li_bl[sel_source]



# prepare TREND
df_metri_ma = ss.df_metri_merged
# quick fix - supress stats if N was too small
df_metri_ma.loc[df_metri_ma["N_VALID"] < 3, "N_ABOVE_BASELINE"] = pd.NA
out_li_ma = prep_fo_map(df_metri_ma)
df_dat_map_ma = out_li_ma[sel_source]



#----------------------------------------------
# prepare AGE 

dft = ss.df_latest_data
# get series with most recent data (with min of days_since)
df_dat_map_age = dft.loc[dft.dropna(subset=["days_since"]).groupby("COUNTRY")["days_since"].idxmin()]
# make plot 

# handle data age metrics 
# load data to local page 
df_lat = ss.df_latest_data.copy()
# set initial row order
df_lat = df_lat.sort_values("days_since", ascending = True)
# # prepare overview 
df_lat["stale_data"] = np.where(df_lat["days_since"] > ss.nw_global*7, "Stale", "Fresh",)
# get overview counts
n_countries_all = df_lat.loc[ :,["COUNTRY"]].drop_duplicates().shape[0]
n_countries_remain = df_lat.loc[df_lat["stale_data"] == "Fresh"  , ["COUNTRY", "stale_data"]].drop_duplicates().shape[0]
n_countries_stale  = n_countries_all - n_countries_remain


# prepare metric boxes 
df_metri_ma, df_trace_ma = prep_for_metric_boxes(ss.df_metri_merged, ss.df_trace_ma, sel_source, outcome = 'PERC_CHANGE')
df_metri_bl, df_trace_bl = prep_for_metric_boxes(ss.df_metri_merged, ss.df_trace_bl, sel_source, outcome = 'REL_BURDEN')







#-------------------------------------------------
# setup page layout 
c00, c01, c02 = st.columns([6,4,8], border=False)
c10, c11      = st.columns([9,9], border=False)
c20, c21      = st.columns([9,9], border=False)

cont00 = c00.container(border=True, height = 240, key = "cont00")
cont01 = c01.container(border=True, height = 240, key = "cont01")
cont02 = c02.container(border=True, height = 240, key = "cont02")

cont10 = c10.container(border=True, height = 250, key = "cont10")
cont11 = c11.container(border=True, height = 250, key = "cont11")

cont20 = c20.container(border=True, height = 250, key = "cont20")
cont21 = c21.container(border=True, height = 250, key = "cont21")


st.markdown("""
<style>

</style>
""", unsafe_allow_html=True)





#----------------------------------------------
# render plots


fig_geo_age = make_geo_map(df_dat_map_age, "days_since", "RdYlGn_r", height = 222, range_color = [0, 20+ss.nw_global*7],
    proj = None,  legend_title = "Data age [Days]" )

fig_geo_bl = make_geo_map(df_dat_map_bl, "REL_BURDEN", "Viridis", height = 222, range_color = [0.0, 2.0], 
    proj = "mollweide", legend_title = "Relative Burden") 

fig_geo_ma = make_geo_map(df_dat_map_ma, "PERC_CHANGE", "Bluered", height = 222, range_color = [-55,55], 
    proj = "mollweide", legend_title = "Trend (Percent change)") 



#----------------------------------------------
# display in pre-organized containers


        
with cont00:
    # st.caption("Overview of data age")
    st.plotly_chart(fig_geo_age, use_container_width=True, config={"scrollZoom": True, "displayModeBar": True,})


with cont10:
    st.plotly_chart(fig_geo_bl, use_container_width=True, config={"scrollZoom": True, "displayModeBar": True,},)


with cont11:
    st.plotly_chart(fig_geo_ma, use_container_width=True, config={"scrollZoom": True, "displayModeBar": True,},)


with cont02:
    st.caption("")
    st.info("coming soon", width = 200)


# quick overview of stale and fresh data 
with cont01:
    st.caption("")
    x1, x2 = st.columns([1,1])
    with x1:
        st.text("Countries with +1 one fresh series")
        st.markdown(f"<p style='color: #00dd00; font-size:1.80rem; font-weight:600;'>N = {int(n_countries_remain)}</p>",
            unsafe_allow_html=True)
    with x2:
        st.text("Countries with all series stale")
        st.markdown(f"<p style='color: #dd0000; font-size:1.80rem; font-weight:600;'>N = {int(n_countries_stale)}</p>",
                unsafe_allow_html=True)

with cont20:
    st.caption("")
    with st.container(border=False, height = 250):
        c1, c2  = st.columns([30, 90])
        for i, row in df_metri_bl.iterrows():
            with c1:
                make_metric_items_baseline(row, height_row = rowheight)
            with c2:
                with st.container(border=True, height=rowheight):
                    st.plotly_chart(
                        make_mini_trace_baseline(row, rowheight, df_trace_bl, ss.trace_x_range_bl, ss.stats_x_range_bl),   
                        use_container_width=True, config={"staticPlot": True})

with cont21:
    st.caption("")
    with st.container(border=False, height = 250):
        c1, c2  = st.columns([30, 90])
        for i, row in df_metri_ma.iterrows():
            with c1:
                make_metric_items_slope(row, height_row = rowheight)
            with c2:
                with st.container(border=True, height=rowheight):
                    st.plotly_chart(
                        make_mini_trace_slope(row, rowheight, df_trace_ma, ss.trace_x_range_ma, ss.stats_x_range_ma),
                        use_container_width=True, config={"staticPlot": True})




