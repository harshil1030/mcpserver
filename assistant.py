import google.generativeai as genai
from tools import scan_exe_files

genai.configure(
    api_key="YOUR_API_KEY"
)

model = genai.GenerativeModel(
    "models/gemini-2.5-flash"
)

user_input = input("Ask AI: ")

# TOOL EXECUTION
if "exe" in user_input.lower():

    result = scan_exe_files(r"D:\apps")

    prompt = f"""
    User asked: {user_input}

    Here are the EXE files found:

    {result}

    Summarize them nicely.
    """

    response = model.generate_content(prompt)

    print("\nAI RESPONSE:\n")
    print(response.text)

else:

    response = model.generate_content(user_input)

    print(response.text)