import json
from groq import Groq
from tools import search_pc, get_file_info, open_file
from dotenv import load_dotenv
import os
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "search_pc",
            "description": "Search the entire PC for files or folders by name",
            "parameters": {
                "type": "object",
                "properties": {
                    "name": {"type": "string", "description": "File or folder name to search for"}
                },
                "required": ["name"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_file_info",
            "description": "Get detailed info about a file or folder (size, type, modified date)",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {"type": "string", "description": "Full path to the file or folder"}
                },
                "required": ["path"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "open_file",
            "description": "Open a file or folder using the default system application",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {"type": "string", "description": "Full path to open"}
                },
                "required": ["path"]
            }
        }
    }
]

TOOL_MAP = {
    "search_pc": search_pc,
    "get_file_info": get_file_info,
    "open_file": open_file
}

def run_agent(user_input: str) -> dict:
    messages = [
        {
            "role": "system",
            "content": """You are a smart file assistant agent. You MUST use tools to answer.
When the user gives a file or folder name:
1. Search the PC for it using search_pc
2. Get info about the best match using get_file_info  
3. Open it using open_file
4. Give a friendly summary of what you found and opened.
If multiple results found, pick the most relevant one.
Always call tools. Never guess file paths."""
        },
        {"role": "user", "content": user_input}
    ]
    
    steps = []

    for _ in range(10):
        response = client.chat.completions.create(
            model="qwen/qwen3-32b",
            messages=messages,
            tools=TOOLS,
            tool_choice="auto"
        )
        
        msg = response.choices[0].message
        
        if not msg.tool_calls:
            return {
                "answer": msg.content,
                "steps": steps
            }
        
        messages.append(msg)
        
        for tool_call in msg.tool_calls:
            tool_name = tool_call.function.name
            tool_args = json.loads(tool_call.function.arguments)
            
            print(f"[Agent] Calling {tool_name} with {tool_args}")
            
            result = TOOL_MAP[tool_name](**tool_args)
            
            steps.append({
                "tool": tool_name,
                "args": tool_args,
                "result": result
            })
            
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(result)
            })
    
    return {"answer": "Agent could not complete the task.", "steps": steps}