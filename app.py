from dotenv import load_dotenv  
from langchain_openai import ChatOpenAI

class llm:
    def __init__(self,model="gpt-4.1-nano"):
        load_dotenv()  # Load environment variables
        self.model = ChatOpenAI(model=model)
        
    def invoke(self,message):
        response=self.model.invoke(message)
        return response



if __name__=="__main__":
    resp1 = llm.invoke("We are building an AI system for processing medical insurance claims.")
    print(resp1)
    resp2 = llm.invoke("What are the main risks in this system?")
    print(resp2)
