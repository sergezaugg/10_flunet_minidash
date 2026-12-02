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
from src.utils_pages import prepre_for_pages_10_13, rm_if_stat_na_per_source


@st.cache_data()
def prep_fo_map(df_metri):
    df_dat00 = df_metri[df_metri["ORIGIN_SOURCE"] == "SENTINEL"]
    df_dat01 = df_metri[df_metri["ORIGIN_SOURCE"] == "NONSENTINEL"]
    df_dat02 = df_metri[df_metri["ORIGIN_SOURCE"] == "NOTDEFINED"]
    df_dat03 = df_metri[df_metri["rel_burden_is_max"] == True]
    # filter only data with a actual stats value 
    df_dat00, df_dat01, df_dat02, df_dat03, dat_info = rm_if_stat_na_per_source(df_dat00, df_dat01, df_dat02, df_dat03, "REL_BURDEN")
    # perp more 
    out_li = { 
    "SENTINEL" : prepre_for_pages_10_13(df_dat00, xvar = "REL_BURDEN"),
    "NONSENTINEL" : prepre_for_pages_10_13(df_dat01, xvar = "REL_BURDEN"),
    "NOTDEFINED" : prepre_for_pages_10_13(df_dat02, xvar = "REL_BURDEN"),
    "COMBINED" : prepre_for_pages_10_13(df_dat03, xvar = "REL_BURDEN"),
    }
    return(out_li)

with st.sidebar:
    st.markdown(f""":primary[Geo distribution burden]""")
    # st.divider()
    source_options = ["COMBINED", "SENTINEL", "NONSENTINEL", "NOTDEFINED", ]
    sel_source = st.radio("Data Source", options=source_options, index=0, key="k_p13_01")
    all_recent_dates = pd.Series(ss.df_metri_merged["ISO_WEEKSTARTDATE"].unique()).sort_values()
    li_colormaps = ["Bluered", "Viridis", "Plasma", "Balance", "RdYlGn_r", "Reds"]
    sel_colormap = st.selectbox("Colormap", options = li_colormaps, index=1, key="k_p13_03", placeholder="select ...")

# prepare 
df_metri_bl = ss.df_metri_merged
# quick fix - supress stats if N was too small
df_metri_bl.loc[df_metri_bl["N_VALID"] < 3, "REL_BURDEN"] = pd.NA
out_li_bl = prep_fo_map(df_metri_bl)
df_dat_map_bl = out_li_bl[sel_source]

# prepare 
df_metri_ma = ss.df_metri_merged
# quick fix - supress stats if N was too small
df_metri_ma.loc[df_metri_ma["N_VALID"] < 3, "N_ABOVE_BASELINE"] = pd.NA
out_li_ma = prep_fo_map(df_metri_ma)
df_dat_map_ma = out_li_ma[sel_source]



#----------------------------------------------
# handle data age map 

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




#----------------------------------------------
# render plots


fig_geo_age = make_geo_map(df_dat_map_age, "days_since", "RdYlGn_r", height = 260, range_color = [0, 20+ss.nw_global*7],
    proj = None,  legend_title = "Data age [Days]", col_bar_horiz = False )



fig_geo_bl = make_geo_map(df_dat_map_bl, "REL_BURDEN", sel_colormap, height = 260, range_color = [0.0, 2.0], legend_title = "Relative Burden") 
if df_dat_map_bl.shape[0] > 0:
    fig_bar_bl = make_bar_plot_pages_10_13(df_dat_map_bl, xvar = "REL_BURDEN", xlabel = "Relative Burden", height = 300, 
    colormap = sel_colormap, range_color = [0,5],)


fig_geo_ma = make_geo_map(df_dat_map_ma, "PERC_CHANGE", sel_colormap, height = 260, range_color = [-55,55], legend_title = "Trend (Percent change)") 
if df_dat_map_ma.shape[0] > 0:
    fig_bar_ma = make_bar_plot_pages_10_13(df_dat_map_ma, xvar = "PERC_CHANGE", xlabel = "Trend (Percent change)", height = 300, 
        colormap = sel_colormap, range_color = [-55,55])



col1, col2 = st.columns([6,6])

with col1:

        
    with st.container(border=True, height = 300):
        st.plotly_chart(fig_geo_age, use_container_width=True, config={"displayModeBar": False})


    with st.container(border=True, height = 300):
        st.plotly_chart(fig_geo_bl, use_container_width=True, config={"scrollZoom": True, "displayModeBar": False,},)


    with st.container(border=True, height = 300):
        st.plotly_chart(fig_geo_ma, use_container_width=True, config={"scrollZoom": True, "displayModeBar": False,},)





with col2:
    with st.container(border=True, height = 300):
        # quick overview of stale and fresh data 
        with st.container(border= False, height = 250):
            a1,a2 = st.columns([2,1], border= False)
            with a1:    
                with st.container(border= True, height = 250):
                    x1, x2 = st.columns([1,1])
                    with x1:
                        st.text("Countries with at least one fresh series")
                        st.markdown(f"<p style='color: #00dd00; font-size:1.80rem; font-weight:600;'>N = {int(n_countries_remain)}</p>",
                            unsafe_allow_html=True)
                    with x2:
                        st.text("Countries with all series stale")
                        st.markdown(f"<p style='color: #dd0000; font-size:1.80rem; font-weight:600;'>N = {int(n_countries_stale)}</p>",
                            unsafe_allow_html=True)
    

# with st.container(border=True, height = 350):
#     if df_dat_map_bl.shape[0] > 0:
#         st.plotly_chart(fig_bar_bl, use_container_width=True, config={"displayModeBar": False})

# with st.container(border=True, height = 350):
#     if df_dat_map_ma.shape[0] > 0:
#         st.plotly_chart(fig_bar_ma, use_container_width=True, config={"displayModeBar": False})



