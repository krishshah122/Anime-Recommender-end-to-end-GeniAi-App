import streamlit as st
from pipeline.pipeline import Recopipeline
from dotenv import load_dotenv
st.set_page_config(page_title="Anime Recommender",layout="wide")
load_dotenv()
@st.cache_resource
def init_pipe():
    return Recopipeline()
pipeline=init_pipe()
st.title("Anime Recommender")
query=st.text_input("Enter your anime prefrences:")
if query:
    with st.spinner("fetching recommendation for you..."):
         response=pipeline.rec(query)
         st.markdown("Recommendations..")
         st.write(response)
         

