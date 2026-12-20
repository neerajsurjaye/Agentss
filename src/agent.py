import ollama
import datetime
import os

MODEL = "qwen3.5:4b"

def get_current_time():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def list_files():
    return os.listdir("./workspace")

tools = [get_current_time, list_files]

available_functions = {
    "get_current_time" : get_current_time,   
    "list_files"  : list_files
}

messages = [
    {
        "role" : "system",
        "content" : """
            You are a simple Local AI assistant,
            You can use tools when nessasary
            Explain what you are doing.
            Never claim you executed a tool if you did not.
        """
    }
]

print("Local AI agent started")

while True:
    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        break

    messages.append({
        "role" : "user",
        "content" : user_input
    })

    response = ollama.chat(
        model=MODEL,
        messages=messages,
        tools=tools
    )

    messages.append(response.message)

    while response.message.tool_calls:

        for tool_call in response.message.tool_calls:

            function_name = tool_call.function.name
            arguments = tool_call.function.arguments

            print(f"\n [Agent Executing : {function_name}]")\

            function = available_functions.get(function_name)

            if function:
                result = function(**arguments)
            else:
                result = "Unknown tool"


            messages.append({
                "role" : "tool",
                "tool_name" : function_name,
                "content" : str(result)
            })

        response = ollama.chat(
            model=MODEL,
            messages=messages,
            tools=tools
        )

        messages.append(response.message)

    print("\nAgent: ", response.message.content)