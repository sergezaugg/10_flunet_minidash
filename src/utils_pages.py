# --------------------
# Author : Serge Zaugg
# Description : functions - streamlit chunks
# --------------------

import pandas as pd
import streamlit as st


@st.cache_data()
def filter_a_data_source(df, c):
    df = df[df["ORIGIN_SOURCE"] == c]
    return df


@st.cache_data
def select_top_n_highest_slope(df, n, sorting_var):
    """select top-n with highest slope in df"""
    df = df.dropna(subset=[sorting_var])
    df = df.sort_values(sorting_var, ascending=False)
    df = df.iloc[0:n].reset_index(drop=True)
    return df


@st.cache_data
def prepre_for_pages_10_13(df, xvar):
    df["ISO_WEEKSTARTDATE_str"] = "" + df["ISO_WEEKSTARTDATE"].dt.strftime("%Y-%m-%d")
    df = df.sort_values(xvar, ascending=False)
    return df


# @st.cache_data
def prepre_for_pages_b(df, xvar):
    df = df.dropna(subset=[xvar])
    return df


@st.cache_data
def rm_if_stat_na_per_source(df_dat00, df_dat01, df_dat02, df_dat03, xvar):
    """Helper function to prepare data for geo pages"""
    df_fresh = pd.DataFrame(
        {
            "SOURCE": ["Fresh"],
            "SENTINEL": [df_dat00["COUNTRY"].nunique()],
            "NONSENTINEL": [df_dat01["COUNTRY"].nunique()],
            "NOTDEFINED": [df_dat02["COUNTRY"].nunique()],
        }
    )

    df_dat00 = prepre_for_pages_b(df_dat00, xvar=xvar)
    df_dat01 = prepre_for_pages_b(df_dat01, xvar=xvar)
    df_dat02 = prepre_for_pages_b(df_dat02, xvar=xvar)
    df_dat03 = prepre_for_pages_b(df_dat03, xvar=xvar)

    df_with_slope = pd.DataFrame(
        {
            "SOURCE": ["Analysable"],
            "SENTINEL": [df_dat00["COUNTRY"].nunique()],
            "NONSENTINEL": [df_dat01["COUNTRY"].nunique()],
            "NOTDEFINED": [df_dat02["COUNTRY"].nunique()],
        }
    )

    # construct a small info data frame
    dat_info = pd.concat(
        [df_fresh, df_with_slope], axis=0, ignore_index=True
    ).T.reset_index()
    dat_info.columns = ["a", "b", "c"]
    dat_info.columns = dat_info.loc[dat_info["a"] == "SOURCE"].iloc[0]
    dat_info = dat_info.drop(
        dat_info.index[dat_info["SOURCE"] == "SOURCE"][0]
    ).reset_index(drop=True)

    return df_dat00, df_dat01, df_dat02, df_dat03, dat_info


@st.cache_data()
def prep_fo_map(df_metri, selector_var, outcome_var):
    df_dat00 = df_metri[df_metri["ORIGIN_SOURCE"] == "SENTINEL"]
    df_dat01 = df_metri[df_metri["ORIGIN_SOURCE"] == "NONSENTINEL"]
    df_dat02 = df_metri[df_metri["ORIGIN_SOURCE"] == "NOTDEFINED"]
    df_dat03 = df_metri[df_metri[selector_var] == True]
    # filter only data with a actual stats value
    df_dat00, df_dat01, df_dat02, df_dat03, dat_info = rm_if_stat_na_per_source(
        df_dat00, df_dat01, df_dat02, df_dat03, outcome_var
    )
    # perp more
    out_li = {
        "SENTINEL": prepre_for_pages_10_13(df_dat00, xvar=outcome_var),
        "NONSENTINEL": prepre_for_pages_10_13(df_dat01, xvar=outcome_var),
        "NOTDEFINED": prepre_for_pages_10_13(df_dat02, xvar=outcome_var),
        "COMBINED": prepre_for_pages_10_13(df_dat03, xvar=outcome_var),
    }
    return out_li


@st.cache_data()
def prep_for_metric_boxes(df_in, df_traces, sel_data_source, selector_var, outcome):
    # spec for COMBINED
    if sel_data_source == "COMBINED":
        df_metri = df_in[df_in[selector_var] == True]
        # get correct traces via the merge-mask trick
        df_mask = df_metri[["COUNTRY", "ORIGIN_SOURCE"]]
        df_trace = df_mask.merge(df_traces, on=["COUNTRY", "ORIGIN_SOURCE"], how="left")
    else:
        df_metri = filter_a_data_source(df_in, sel_data_source)
        df_trace = filter_a_data_source(df_traces, sel_data_source)
    # needed to sort an rm NAs
    df_metri = select_top_n_highest_slope(df_metri, n=99999, sorting_var=outcome)
    #
    return df_metri, df_trace
