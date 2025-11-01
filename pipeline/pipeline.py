from src.vector_store import VectorStoreBuilder
from src.recommender import AnimeRecommender
from config.config import GROQ_API_KEY, GROQ_API_KEY, MODEL_NAME
from utils.logger import get_logger
from utils.custom_exceptions import CustomException 


# Logger initialisieren
logger = get_logger(__name__)

class AnimeRecommendationPipeline:
    def __init__(self, persist_dir="chroma_db"):
        try: 
            logger.info("Initialisiere Wiedererkennungspipeline...")
            vector_builder = VectorStoreBuilder( csv_path="", persist_dir=persist_dir) 
            retriever=vector_builder.load_vector_store().as_retriever()
            self.recommender=AnimeRecommender(retriever,GROQ_API_KEY,MODEL_NAME)
            logger.info("Pipeline erfolgreich initialisiert...")

        except Exception as e:
            logger.error(f"Fehler bei der Initialisierung der Pipeline: {str(e)}")
            raise CustomException("Fehler während der Pipeline-Initialisierung" , e)

    def recommend(self,query:str) -> str:
        try:
            logger.info(f"Anfrage erhalten: {query}")

            recommendation = self.recommender.get_recommendation(query)

            logger.info("Empfehlung erfolgreich generiert...")
            return recommendation
        except Exception as e:
            logger.error(f"Fehler beim Erhalt der Empfehlung: {str(e)}")
            raise CustomException("Fehler während des Erhalts der Empfehlung" , e)


