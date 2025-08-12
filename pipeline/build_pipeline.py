from src.dataloader import AnimeData
from src.vectorestore import Vecstore
from dotenv import load_dotenv
from utils.logger import get_logger
from utils.custom_exception import CustomException

load_dotenv()

logger = get_logger(__name__)

def main():
    try:
        logger.info("Starting to build pipeline...")

        loader = AnimeData("data/anime_with_synopsis.csv" , "data/anime_updated.csv")
        processed_csv = loader.loadnproc()

        logger.info("Data  loaded and processed...")

        vector_builder = Vecstore(processed_csv)
        vector_builder.build_savevec()

        logger.info("Vector store Built sucesfully....")

        logger.info("Pipelien built sucesfuly....")
    except Exception as e:
            logger.error(f"Failed to execute pipeline {str(e)}")
            raise CustomException("Error during pipeline " , e)
    
if __name__=="__main__":
     main()
