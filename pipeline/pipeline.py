from src.vectorestore import Vecstore
from src.recommender import Recommender
from config.config import GROQAPI,Model
from utils.logger import get_logger
logger=get_logger(__name__)
class Recopipeline:
    def __init__(self,persist_dir="chroma_db"):
        try:
            logger.info("initializing pipeline")
            vecbuild= Vecstore(csvpath="",data_dir=persist_dir)
            retriever=vecbuild.load_vec().as_retriever()
            self.recommender=Recommender(retriever,GROQAPI,Model)
            logger.info("pipeline initilaized")
        except Exception as e:
            logger.error(f"Failed to initialize{str(e)}")
            raise
    def rec(self,query:str)->str:
        try:
            logger.info(f"query recieved{query}")
            recommendation=self.recommender.get_recomm(query)
            logger.info("recommendation genrated succesfully")
            return recommendation
        except Exception as e:
             logger.error(f"failed to get a recommendation: {str(e)}")
             return f"Error: {str(e)}"

        
    