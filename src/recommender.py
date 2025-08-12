from langchain.chains import RetrievalQA
from langchain_groq import ChatGroq
from src.prompt_temp import get_prompt
class Recommender:
      def __init__(self,retriever,api_key:str,model_name:str):
          self.llm=ChatGroq(api_key=api_key,model=model_name,temperature=0)
          self.prompt=get_prompt()
          self.qachain=RetrievalQA.from_chain_type(llm=self.llm,chain_type="stuff",retriever=retriever,return_source_documents=True,chain_type_kwargs={"prompt":self.prompt})
      def get_recomm(self, query: str):
         result = self.qachain({"query": query})
         return result.get("result") or result.get("output_text", "No result found.")
