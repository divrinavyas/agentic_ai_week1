import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv(override=True)
openai_api_key = os.getenv("OPENAI_API_KEY")

if openai_api_key:
    print(f"Openai API Key exists: Starts with {openai_api_key[:8]}")
else:
    print("OpenAI API Key does not exist.")
    
openai_model_client = OpenAI()
messages1 = [{"role": "user", "content":"Please propose a business area/industry that might be worth explaoring an Agenti AI opportunity. Only output the business area/industry."}]
response_business_area = openai_model_client.chat.completions.create(
    model="gpt-4.1-nano",
    messages=messages1
)
business_area = response_business_area.choices[0].message.content
print("Business Area/Industry:", business_area)
messages2 = [{"role":"user", "content": f"Identify a pain point in the business area/industry:{business_area}. Output only the pain point"}]
response_pain_point = openai_model_client.chat.completions.create(
    model="gpt-4.1-nano",
    messages=messages2
)
pain_point = response_pain_point.choices[0].message.content
print("Pain Point:", pain_point)
messages3 = [{"role":"user","content": f"Suggest an Agentic AI solution for the following pain point: {pain_point}"}]
response_agentic_ai_soln= openai_model_client.chat.completions.create(
    model="gpt-4.1-nano",
    messages=messages3
)
agentic_ai_solution = response_agentic_ai_soln.choices[0].message.content
print("Agentic AI Solution:", agentic_ai_solution)
