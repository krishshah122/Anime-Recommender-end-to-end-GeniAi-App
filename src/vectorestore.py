from langchain.text_splitter import CharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders.csv_loader import CSVLoader
from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv
import os
load_dotenv()
HUGGINGAPI=os.getenv("HUGGINGAPI")
class Vecstore:
     def __init__(self,csvpath:str,data_dir:str="chroma_db"):
         self.csvpath=csvpath
         self.data_dir=data_dir
         self.embeddings=HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
     def build_savevec(self):
          loader=CSVLoader(file_path=self.csvpath,encoding='utf-8')
          data=loader.load()
          spliter=CharacterTextSplitter(chunk_size=1000,chunk_overlap=0)
          texts=spliter.split_documents(data)
          db=Chroma.from_documents(
            texts,
            self.embeddings,
            persist_directory=self.data_dir
             )
          db.persist()
     def load_vec(self):
          return Chroma(persist_directory=self.data_dir,embedding_function=self.embeddings)

