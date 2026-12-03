#--------------------             
# Author : Serge Zaugg
# Description : functions that render display items
#--------------------

import numpy as np
import streamlit as st
import plotly.express as px
import pandas as pd
from config import cc
from plotly.subplots import make_subplots


@st.cache_data
def make_metric_items_slope(row, height_row):
    with st.container(border= True, height = height_row):
        st.markdown(
            f"<span style='font-size:15px'>{row['COUNTRY']} </span>"
            f"<span style='font-size:13px; color:grey'>{"Trend"}<br></span>"
            f"<span style='font-size:24px'>{f"{int(row['PERC_CHANGE']):+d} %"}<br></span>"
            f"<span style='font-size:13px; color:grey'>{row['ISO_WEEKSTARTDATE'].strftime('%Y-%m-%d')}<br></span>"
            f"<span style='font-size:13px; color:grey'>{row['ORIGIN_SOURCE'][:8]}<br></span>",
            unsafe_allow_html=True,
        )

@st.cache_data
def make_mini_trace_slope(row, height_row, df_for_trace, xrange, stats_x_range):
    df_subset = df_for_trace[df_for_trace["COUNTRY"] == row['COUNTRY']]
    fig = px.line(
        df_subset, 
        x = 'ISO_WEEKSTARTDATE', 
        y = 'INF_MA', 
        height = int(0.75*height_row), 
        color_discrete_sequence=[cc["traces"]["basic"]],
        )
    # # plot latest vals (used to compute slope) in another color 
    dfb = df_subset[df_subset['ISO_WEEKSTARTDATE'] > stats_x_range[0]]
    fig.update_xaxes(showticklabels=True)
    fig.add_scatter(x=dfb["ISO_WEEKSTARTDATE"],y=dfb["INF_MA"],
        mode="lines",
        line=dict(color = cc["traces"]["hot"]), 
        showlegend=False)
    fig.add_hline(y=row['INF_ALL_BASELINE'], line_width=1, line_dash="dot", line_color="green")
    fig.add_vline(x=stats_x_range[0], line_width=1, line_dash="dot", line_color="grey")
    fig.update_layout(margin=dict(l=10, r=10, t=10, b=0), xaxis_title=None, yaxis_title=None)
    fig.update_xaxes(showline = True, linewidth=0.8, mirror=True, range=xrange, showgrid=False)
    fig.update_yaxes(showline = True, linewidth=0.8, mirror=True, rangemode="tozero", showgrid=False) 
    return fig

@st.cache_data
def make_metric_items_baseline(row, height_row):
    with st.container(border= True, height = height_row):
        st.markdown(
            f"<span style='font-size:15px'>{row['COUNTRY']} </span>"
            f"<span style='font-size:13px; color:grey'>{"Burden"}<br></span>"
            f"<span style='font-size:24px'>{np.round(row['REL_BURDEN'], 1)}<br></span>"
            f"<span style='font-size:13px; color:grey'>{row['ISO_WEEKSTARTDATE'].strftime('%Y-%m-%d')}<br></span>"
            f"<span style='font-size:13px; color:grey'>{row['ORIGIN_SOURCE'][:8]}<br></span>",
            unsafe_allow_html=True,
        )

@st.cache_data
def make_mini_trace_baseline(row, height_row, df_for_trace, trace_x_range, stats_x_range):
    df_subset = df_for_trace[df_for_trace["COUNTRY"] == row['COUNTRY']]
    fig = px.line(
        df_subset, 
        x = 'ISO_WEEKSTARTDATE', 
        y = 'INF_ALL', 
        height = int(0.75*height_row), 
        color_discrete_sequence=[cc["traces"]["basic"]],
    )
    dfb = df_subset[df_subset['ISO_WEEKSTARTDATE'] > stats_x_range[0]]
    fig.add_scatter(x=dfb["ISO_WEEKSTARTDATE"],y=dfb["INF_ALL"],
        mode="lines",
        line=dict(color = cc["traces"]["hot"]), 
        showlegend=False)
    fig.update_layout(margin=dict(l=10, r=10, t=10, b=0), xaxis_title=None, yaxis_title=None)
    fig.update_xaxes(showline = True, linewidth=0.8, mirror=True, range=trace_x_range, showgrid=False)
    fig.update_yaxes(showline = True, linewidth=0.8, mirror=True, rangemode="tozero", showgrid=False)
    fig.add_hline(y=row['INF_ALL_BASELINE'], line_width=1, line_dash="dot", line_color="green")
    fig.add_hrect(y0=0.0, y1=row['INF_ALL_BASELINE'], fillcolor="pink", opacity=0.10, line_width=0, layer="below")
    fig.add_vline(x=stats_x_range[0], line_width=1, line_dash="dot", line_color="grey")
    return fig

@st.cache_data
def make_geo_map(df, var, colormap, height, range_color, legend_title, proj = "mollweide", col_bar_horiz = False): 
    # mollweide , orthographic , natural earth
    fig = px.choropleth(
        df,
        locations="COUNTRY",
        color=var,
        labels={var: legend_title},
        locationmode="ISO-3",
        projection=proj,
        color_continuous_scale=colormap, 
        range_color=range_color, 
        height=height,
    )

    fig.update_geos(
        showframe=False, showcoastlines=True, showcountries=True,
        showocean=True, oceancolor="#1e5a8a", bgcolor="black",
        domain=dict(x=[0, 1], y=[0.0, 1]),
        projection_scale=0.99,   
    )

    bar_dict = dict(title=dict(text=legend_title, side="right"), len=0.8, thickness=12,
                    orientation="v", 
                    x=1.05, xanchor="left", 
                    y=0.05, yanchor="bottom")
    if col_bar_horiz :
        bar_dict = dict(title=dict(text=legend_title, side="top"),
                    orientation="h", x=0.5, xanchor="center", y=0.75, yanchor="bottom", len=0.8, thickness=12,)

    fig.update_layout(
        margin=dict(l=0, r=0, t=0, b=0),
        paper_bgcolor="black",
        plot_bgcolor="black",
        coloraxis_colorbar=bar_dict,
    )

    fig.update_yaxes(fixedrange=True)

    return fig


