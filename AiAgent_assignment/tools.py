from langchain.tools import tool



@tool
def calculator(expression: str) -> str:
    """
    Perform basic mathematical calculations.
    Example: 5 + 7 * 2
    """

    try:
        result = eval(expression)
        return f"Result: {result}"
    except Exception as e:
        return f"Error: {str(e)}"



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
    Get student name from student ID.
    Example: 101
    """

    name = students.get(student_id)

    if name:
        return f"Student Name: {name}"
    else:
        return "Student ID not found"