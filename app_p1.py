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

    llm = llm()
    resp1 = llm.invoke("We are building an AI system for processing medical insurance claims.")
    print("Response 1",resp1)
    resp2 = llm.invoke("What are the main risks in this system?")
    print("Response 2",resp2)


"""
Reflection:

1. Why did string-based invocation fail?
2. Why does message-based invocation work?
3. What would break in a production AI system if we ignore message history?
"""