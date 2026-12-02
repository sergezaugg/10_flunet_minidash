#--------------------             
# Author : Serge Zaugg
# Description : trend (slope) 
#--------------------

from streamlit import session_state as ss
import plotly.express as px
import pandas as pd
import streamlit as st
from src.utils_pages import filter_a_data_source
from src.utils_pages import select_top_n_highest_slope
from src.utils_plots import make_metric_items_slope,    make_mini_trace_slope
from src.utils_plots import make_metric_items_baseline, make_mini_trace_baseline

with st.sidebar:
    sel_data_source = st.radio(label = "Data Source", options = ["COMBINED", "SENTINEL", "NONSENTINEL", "NOTDEFINED"], index=0, key="xcndhfgetr")
 
# # apply user's choice 
# df_metri_ma = ss.df_metri_merged.copy()   

# spec for COMBINED
@st.cache_data()
def prep_for_metric_boxes(df_in, sel_data_source, outcome):
    if sel_data_source == "COMBINED":
        df_metri = df_in[df_in["perc_change_is_max"] == True]
        # get correct traces via the merge-mask trick
        df_mask = df_metri[['COUNTRY','ORIGIN_SOURCE']]
        df_trace = df_mask.merge(ss.df_trace_ma, on=['COUNTRY','ORIGIN_SOURCE'], how="left")
    else :
        df_metri = filter_a_data_source(df_in, sel_data_source) 
        df_trace = filter_a_data_source(ss.df_trace_ma, sel_data_source) 
    # quick fix - supress stats if N was too small
    df_metri.loc[df_metri["N_VALID"] < 3, outcome] = pd.NA
    # needed to sort an rm NAs 
    df_metri = select_top_n_highest_slope(df_metri, n=99999, sorting_var = outcome) 
    #
    return df_metri, df_trace





df_metri_ma, df_trace_ma = prep_for_metric_boxes(ss.df_metri_merged, sel_data_source, outcome = 'PERC_CHANGE')
df_metri_bl, df_trace_bl = prep_for_metric_boxes(ss.df_metri_merged, sel_data_source, outcome = 'REL_BURDEN')

# st.write(df_metri_bl['COUNTRY'].unique().shape)
# st.write(df_trace_bl['COUNTRY'].unique().shape)



rowheight = 150

with st.container(border = False, height = 300):
    c1, c2, _, _  = st.columns([50, 90, 50, 90])
    for i, row in df_metri_ma.iterrows():
        with c1:
            make_metric_items_slope(row, height_row = rowheight)
        with c2:
            with st.container(border=True, height=rowheight):
                st.plotly_chart(
                    make_mini_trace_slope(row, rowheight, df_trace_ma, ss.trace_x_range_ma, ss.stats_x_range_ma),
                    use_container_width=True, config={"staticPlot": True})

st.divider()

with st.container(border = False, height = 800):
    c1, c2, _, _  = st.columns([50, 90, 50, 90])
    for i, row in df_metri_bl.iterrows():
        with c1:
            make_metric_items_baseline(row, height_row = rowheight)
        with c2:
            with st.container(border=True, height=rowheight):
                st.plotly_chart(
                    make_mini_trace_baseline(row, rowheight, df_trace_bl, ss.trace_x_range_bl, ss.stats_x_range_bl),   
                    use_container_width=True, config={"staticPlot": True})


