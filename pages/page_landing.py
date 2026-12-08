# --------------------
# Author : Serge Zaugg
# Description :
# --------------------

import streamlit as st
from streamlit import session_state as ss

from src.utils_pages import prep_fo_map, prep_for_metric_boxes
from src.utils_plots import (
    make_geo_map,
    make_metric_items_baseline,
    make_metric_items_slope,
    make_mini_trace_baseline,
    make_mini_trace_slope,
    plot_trace_fragm,
)

rowheight = 150  # metrics and mini-maps

with st.sidebar:
    source_options = [
        "COMBINED",
        "SENTINEL",
        "NONSENTINEL",
        "NOTDEFINED",
    ]
    sel_source = st.radio(
        "Data Source", options=source_options, index=0, key="k_p13_01"
    )
    li_colormaps = ["Viridis", "Plasma", "Bluered", "Balance", "Reds"]
    sel_colormap = st.selectbox(
        "Colormap Age",
        options=li_colormaps,
        index=0,
        key="k_p13_03a",
        placeholder="select ...",
    )

# prepare BURDEN
df_metri_bl = ss.df_metri_bl
out_li_bl = prep_fo_map(
    df_metri_bl, selector_var="rel_burden_is_max", outcome_var="REL_BURDEN"
)
df_dat_map_bl = out_li_bl[sel_source]

# prepare TREND
df_metri_ma = ss.df_metri_ma
out_li_ma = prep_fo_map(
    df_metri_ma, selector_var="perc_change_is_max", outcome_var="PERC_CHANGE"
)
df_dat_map_ma = out_li_ma[sel_source]

# basic count summaries
n_all_countries = ss.df_dat["COUNTRY_CODE"].unique().shape[0]
n_burde_avail = (
    df_dat_map_bl[["COUNTRY", "REL_BURDEN"]]
    .drop_duplicates(subset=["COUNTRY"], keep="first")
    .shape[0]
)
n_trend_avail = (
    df_dat_map_ma[["COUNTRY", "PERC_CHANGE"]]
    .drop_duplicates(subset=["COUNTRY"], keep="first")
    .shape[0]
)

# prepare metric boxes
df_metri_ma, df_trace_ma = prep_for_metric_boxes(
    ss.df_metri_ma,
    ss.df_trace_ma,
    sel_source,
    selector_var="perc_change_is_max",
    outcome="PERC_CHANGE",
)
df_metri_bl, df_trace_bl = prep_for_metric_boxes(
    ss.df_metri_bl,
    ss.df_trace_bl,
    sel_source,
    selector_var="rel_burden_is_max",
    outcome="REL_BURDEN",
)

# -------------------------------------------------
# setup page layout
c01, c02 = st.columns([4, 16], border=False)
c10, c11 = st.columns([9, 9], border=False)
c20, c21 = st.columns([9, 9], border=False)

cont01 = c01.container(border=True, height=240, key="cont01")
cont02 = c02.container(border=True, height=240, key="cont02")

cont10 = c10.container(border=True, height=250, key="cont10")
cont11 = c11.container(border=True, height=250, key="cont11")

cont20 = c20.container(border=True, height=250, key="cont20")
cont21 = c21.container(border=True, height=250, key="cont21")


# ----------------------------------------------
# render plots

fig_geo_bl = make_geo_map(
    df_dat_map_bl,
    "REL_BURDEN",
    sel_colormap,
    height=215,
    range_color=[0.0, 2.0],
    proj="mollweide",
    legend_title="Relative Burden",
)

fig_geo_ma = make_geo_map(
    df_dat_map_ma,
    "PERC_CHANGE",
    sel_colormap,
    height=215,
    range_color=[-55, 55],
    proj="mollweide",
    legend_title="Trend (Percent change)",
)


# ----------------------------------------------
# display in pre-organized containers

with cont10:
    st.plotly_chart(
        fig_geo_bl,
        width="stretch",
        config={
            "scrollZoom": True,
            "displayModeBar": True,
        },
        key="k_geo_bl01",
    )

with cont11:
    st.plotly_chart(
        fig_geo_ma,
        width="stretch",
        config={
            "scrollZoom": True,
            "displayModeBar": True,
        },
        key="k_geo_ma01",
    )

with cont02:
    plot_trace_fragm(df=ss.df_data, source=sel_source, ss=ss, height=200)


# quick overview of stale and fresh data
with cont01:
    st.caption("")
    grid = st.grid(
        columns=2, min_column_width=30, gap="small", vertical_alignment="center"
    )

    # with grid.cell():
    grid.caption("Countries total")
    grid.markdown(
        f"<p style='color: #EDE9FE; font-size:1.3rem; font-weight:600;'>N = {int(n_all_countries)}</p>",
        unsafe_allow_html=True,
    )
    grid.caption("Rel. Burden can be derived")
    grid.markdown(
        f"<p style='color: #EDE9FE; font-size:1.3rem; font-weight:600;'>N = {int(n_burde_avail)}</p>",
        unsafe_allow_html=True,
    )
    grid.caption("Perc. Change can be derived")
    grid.markdown(
        f"<p style='color: #EDE9FE; font-size:1.3rem; font-weight:600;'>N = {int(n_trend_avail)}</p>",
        unsafe_allow_html=True,
    )

# ----------------------------
# Initialize navigation
if "rank_bl" not in st.session_state:
    st.session_state.rank_bl = 0
if "rank_ma" not in st.session_state:
    st.session_state.rank_ma = 0


@st.fragment
def rank_navig_bl():
    with cont20:
        st.text("")
        n = len(df_metri_bl)

        c0, c1, c2 = st.columns([12, 30, 90])

        with c0:
            if st.button("▲", width="stretch", key="k_b_1_bl"):
                if st.session_state.rank_bl > 0:
                    st.session_state.rank_bl -= 1
            if st.button("▼", width="stretch", key="k_b_2_bl"):
                if st.session_state.rank_bl < n - 1:
                    st.session_state.rank_bl += 1
            if st.button("Top", width="stretch", key="k_b_3_bl"):
                st.session_state.rank_bl = 0
            st.caption("Rank " + str(st.session_state.rank_bl + 1))

        # Display selected item
        row_bl = df_metri_bl.iloc[st.session_state.rank_bl]

        with c1:
            make_metric_items_baseline(row_bl, height_row=rowheight)
        with c2:
            with st.container(border=True, height=rowheight):
                st.plotly_chart(
                    make_mini_trace_baseline(
                        row_bl,
                        rowheight,
                        df_trace_bl,
                        ss.trace_x_range_bl,
                        ss.stats_x_range_bl,
                    ),
                    width="stretch",
                    config={
                        "scrollZoom": False,
                        "displayModeBar": False,
                    },
                )


@st.fragment
def rank_navig_ma():
    with cont21:
        st.text("")
        n = len(df_metri_ma)

        c0, c1, c2 = st.columns([12, 30, 90])

        with c0:
            if st.button("▲", width="stretch", key="k_b_1_ma"):
                if st.session_state.rank_ma > 0:
                    st.session_state.rank_ma -= 1
            if st.button("▼", width="stretch", key="k_b_2_ma"):
                if st.session_state.rank_ma < n - 1:
                    st.session_state.rank_ma += 1
            if st.button("Top", width="stretch", key="k_b_3_ma"):
                st.session_state.rank_ma = 0
            st.caption("Rank " + str(st.session_state.rank_ma + 1))

        # Display selected item
        row_ma = df_metri_ma.iloc[st.session_state.rank_ma]

        with c1:
            make_metric_items_slope(row_ma, height_row=rowheight)
        with c2:
            with st.container(border=True, height=rowheight):
                st.plotly_chart(
                    make_mini_trace_slope(
                        row_ma,
                        rowheight,
                        df_trace_ma,
                        ss.trace_x_range_ma,
                        ss.stats_x_range_ma,
                    ),
                    width="stretch",
                    config={
                        "scrollZoom": False,
                        "displayModeBar": False,
                    },
                )


rank_navig_bl()

rank_navig_ma()
