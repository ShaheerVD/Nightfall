#llm client, run locally using Ollama for now since im too broke to pay for OpenAI or an API
import requests

#llm client class
class LLMClient:
    #initialize with model name
    def __init__(self,model="llama3.2:3b"):
        self.model=model
        self.base_url="http://localhost:11434"
    
    #generate response from llm
    def generate(self,system_prompt,user_prompt):
        url=f"{self.base_url}/api/generate"
        #construct payload
        payload={
            "model":self.model,
            "prompt":system_prompt+"\n\nUser: "+user_prompt,
            "stream":False
        }
        #make request
        response=requests.post(url,json=payload)
        data=response.json()
        return data["response"]    
    
#global llm client
llm=LLMClient()    