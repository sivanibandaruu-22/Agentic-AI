#Autogen with ai agent()
#pip install autogen
import autogen 

config_list=[{
    "model":"llama-3.3-70b-versatile",
    "api_key":"",
    "base_url":"https://api.groq.com/openai/v1"
}]

assistant = autogen.AssistantAgent(
    name="Assistant",
    llm_config={"config_list":config_list}
)
user_proxy=autogen.UserProxyAgent(
    name="User",
    code_execution_config={
        "use_docker": False
    }
)
task="Write a python function to calculate the factorial of a number."

user_proxy.initiate_chat(assistant,task)