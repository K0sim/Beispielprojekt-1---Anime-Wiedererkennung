from langchain_classic.chains import RetrievalQA
from langchain_groq import ChatGroq
from src.prompt_vorlage import get_anime_prompt

from langchain_groq import ChatGroq
from src.prompt_vorlage import get_anime_prompt
from langchain_core.prompts import ChatPromptTemplate

# Achtung: Langchain verwendet hier "retriever" und nicht "vector_store" direkt
# Der Retriever ist eine Abstraktionsebene über dem Vektorspeicher
# beim Import beachten: Langchain Unterpaket community

class AnimeRecommender:
    def __init__(self, retriever, api_key: str, model_name: str):
        # ChatGroq: bei der aktuellen lib heißt der Parameter "model"
        self.llm = ChatGroq(api_key=api_key, model=model_name, temperature=0)

        # Dein PromptTemplate bleibt genau wie du ihn definiert hast
        self.prompt = get_anime_prompt()

        # Alte, stabile Retrieval-Chain (aus langchain-classic)
        self.qa_chain = RetrievalQA.from_chain_type(
            llm=self.llm,
            chain_type="stuff",
            retriever=retriever,
            return_source_documents=False,
            chain_type_kwargs={"prompt": self.prompt},
        )

    def get_recommendation(self, query: str):
        """Führt die Anfrage aus und gibt die Antwort zurück"""
        result = self.qa_chain.invoke({"query": query})
        return result["result"]
