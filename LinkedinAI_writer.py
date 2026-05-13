from dotenv import load_dotenv
import os

from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

# Load environment variables
load_dotenv()

# Initialize Gemini LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0.0
)

# Prompt Template
prompt = PromptTemplate(
    input_variables=["topic", "tone", "target_audience"],
    template="""
You are an AI Linkedin post generator optimized to write concise, professional posts in 50 words.

Create a linkedin post on topic:{topic}.

Tone: {tone}

Target Audience: {target_audience}

"""
)

# User Input
topic = input("Topic: ")
tone = input("Tone: ")
target_audience = input("Target Audience: ")

# Create Final Prompt
final_prompt = prompt.format(
    topic=topic,
    tone=tone,
    target_audience=target_audience
)

# Generate Response
response = llm.invoke(final_prompt)

# Print Output
print("\nGenerated Linkedin Post:\n")
print(response.content)