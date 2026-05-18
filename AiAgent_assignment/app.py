from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import initialize_agent
from langchain.agents import AgentType
from langchain.tools import tool

load_dotenv()



@tool
def calculator(expression: str) -> str:
    """
    Perform mathematical calculations
    """

    try:
        result = eval(expression)
        return f"Result: {result}"

    except Exception as e:
        return str(e)




students = {
    "101": "Shashwat",
    "102": "Amisha",
    "103": "Pranav",
    "104": "Pranjal",
    "105": "Madhvi",
    "106": "Twisha",
    "107": "Mann"
}


@tool
def id_lookup(student_id: str) -> str:
    """
    Find student name using student ID
    """

    if student_id in students:
        return students[student_id]

    return "ID not found"




llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)



tools = [calculator, id_lookup]



agent = initialize_agent(
    tools,
    llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)



print("Chatbot Started...\n")

while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    response = agent.run(user_input)

    print("\nBot:", response)
    print()