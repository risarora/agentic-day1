from dotenv import load_dotenv  
from langchain_openai import ChatOpenAI

from langchain_core.messages import SystemMessage,HumanMessage

messages = [
    SystemMessage(content="You are a senior AI architect reviewing production systems."),
    HumanMessage(content="We are building an AI system for processing medical insurance claims."),
    HumanMessage(content="What are the main risks in this system?")
]

class llm :
    def __init__(self,model="gpt-4.1-nano"):
        load_dotenv()
        self.model=ChatOpenAI(model=model)

    def invoke(self,message):
        response = self.model.invoke(message)
        return response



llm=llm()
llm.invoke(messages)

"""
Reflection:

1. Why did string-based invocation fail?
Becuase LLMs are inheritly Stateless hence the second message was a new conversation for LLM
2. Why does message-based invocation work?
Because we are maintaining teh context
3. What would break in a production AI system if we ignore message history?
Every Message will be a new Message
"""