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
    input_variables=["situation", "batsman_name", "Bowler_name", "over_number","commentary_tone","commentrator_name"],
    template="""
You are an AI commentary generator and that you need to generate in 50 words with emojis relevant to the situation and commentary_tone.

Create ai commentary text on situation:{situation}.
Tone: {commentary_tone}
commentrator: {commentrator_name}
batsman: {batsman_name}
Bowler: {Bowler_name}
over number: {over_number}

"""
)

# User Input
situation= input("situation: ")
batsman_name = input("Batsman Name: ")
Bowler_name = input("Bowler Name: ")
over_number = input("Over Number: ")
commentary_tone = input("Commentary Tone: ")
commentrator_name = input("Commentator Name: ")

# Create Final Prompt
final_prompt = prompt.format(
    situation=situation,
    batsman_name=batsman_name,
    Bowler_name=Bowler_name,
    over_number=over_number,
    commentary_tone=commentary_tone,
    commentrator_name=commentrator_name
)

# Generate Response
response = llm.invoke(final_prompt)

# Print Output
print("\nGenerated Cricket Commentary:\n")
print(response.content)