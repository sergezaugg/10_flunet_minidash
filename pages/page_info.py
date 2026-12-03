#--------------------             
# Author : Serge Zaugg
# Description : text-only page with general info 
#--------------------

from streamlit import session_state as ss
import streamlit as st

c1, c2, c3 = st.columns([30, 30, 2])
with c1:

    with st.container(border=True):
        st.markdown("""
        #### About this web-app:  
        Global Influenza Monitor provides an overview of global influenza virus detections using data from the WHO FluNet surveillance system.
        Visualizations highlight recent activity and deviations from historical baselines.
        Explore geographic patterns to identify countries with increasing or unusually high detection levels.
        Reported detections reflect surveillance and testing practices, which vary across countries and over time.
        This app is an exploratory data analysis tool, not a substitute for official public health assessments.
        """)

    with st.container(border=True):
        st.markdown("""
        #### Data source:  
        Data is downloaded from the WHO API  
        `https://xmart-api-public.who.int/FLUMART/VIW_FNT?$format=csv`
        """)

    with st.container(border=True):
        st.markdown('''
        #### Author:
        Serge Zaugg ( 
        [GitHub](https://github.com/sergezaugg))
        ''')
   

