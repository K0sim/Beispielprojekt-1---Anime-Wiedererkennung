from src.data_loader import AnimeDataLoader
from src.vector_store import VectorStoreBuilder
from dotenv import load_dotenv
from utils.logger import get_logger
from utils.custom_exceptions import CustomException

load_dotenv() 

logger=get_logger(__name__)

def main():
    try:
        logger.info("Starte Pipeline-Erstellungsprozess...")

        loader=AnimeDataLoader("data/anime_with_synopsis.csv", "data/processed_anime.csv")
        # lade und verarbeite die Daten
        processed_csv = loader.load_and_process()
        logger.info("Daten erfolgreich geladen und verarbeitet.")

        vector_builder = VectorStoreBuilder(processed_csv)
        vector_builder.build_and_save_vectorstore() 
        logger.info("Vektorspeicher erfolgreich erstellt und gespeichert.")
        logger.info("Pipeline-Erstellungsprozess abgeschlossen.")
    except Exception as e:
        logger.error(f"Fehler bei der Ausführung der Pipeline: {str(e)}")
        raise CustomException("Fehler während der Pipeline-Ausführung" , e)    
if __name__ == "__main__":
    main()                           