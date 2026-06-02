#AI Agentic with Groq AI model
#pip install groq
from groq import Groq

class AIGROQAgent:
    def __init__(self,api_key, model_name="llama-3.3-70b-versatile"):

        #Initialize groq client
        self.client = Groq(api_key=api_key)
        self.model_name = model_name

    def generate_response(self,prompt):
        #Generate response using groq Clinet
        response = self.client.chat.completions.create(
            model = self.model_name,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.7,
            max_tokens=1024
        )

        return response.choices[0].message.content
    
    def execute_task(self, task_details):
        task_prompt=f"""
        you are an autonomous Ai agent.
        Task
        {task_details}
        provide the step-by-step process to solve.
        """
        return self.generate_response(task_prompt)
    
    #Learning /Reflection Process
    def learn_from_experience(self, experience_details):
        learning_prompt=f"""
        you are an autoomous AI agent
        Analyze the following experience
        and provide insights for improvement

        Experience
        {experience_details}
        Reflect on this experience and provide insights for improvement
        """
        return self.generate_response(learning_prompt)
    
if __name__ == "__main__":
    API_key = ""
    agent = AIGROQAgent(API_key)

    """prompt = input("Enter your prompt:")
    response= agent.generate_response(prompt)
    print("AI Response:",response)

    prompt1="provide the top 3 bike company list with details"
    response1=agent.execute_task(prompt1)
    print("AI response for task1:",response1)"""

    prompt2="Students enjoyed hands-on AI demos but struggled with R language"
    response2=agent.learn_from_experience(prompt2)
    print("AI response for task1:",response2)
    