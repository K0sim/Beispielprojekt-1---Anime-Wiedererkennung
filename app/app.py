import streamlit as st
from pipeline.pipeline import AnimeRecommendationPipeline
from dotenv import load_dotenv


st.set_page_config(page_title="Anime Empfehlungen", layout="wide")

load_dotenv()

@st.cache_resource
def init_pipeline():
    return AnimeRecommendationPipeline() 


pipeline = init_pipeline() 
st.title("Anime Empfehlungssystem") 

query = st.text_input("Welche Art von Anime magst du?")
if query:
    with st.spinner("Generiere Empfehlung..."):
        response = pipeline.recommend(query)
        st.markdown("### Empfehlung")
        st.write(response) 
        