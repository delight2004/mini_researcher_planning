from agentic_patterns.tool_pattern.tool import Tool
from agentic_patterns.utils.completions import ChatHistory
from agentic_patterns.utils.completions import update_chat_history
from agentic_patterns.utils.completions import build_prompt_structure
from agentic_patterns.tool_pattern.tool_agent import extract_tag_content
from groq import Groq
import json
from dotenv import load_dotenv
import os
import re

load_dotenv()


api_key = os.getenv("GROQ_API_KEY")

client = Groq(api_key=api_key)
model = "openai/gpt-oss-120B"


REACT_SYSTEM_PROMPT = """You operate by running a loop with the following steps: Thought, Action, Observation.
You are provided with function signatures <tools></tools> XML tags.
You may call one or more more functions to assist with the user query.
Don't make assumptions about what values to plug into functions. Pay special attention to the 'arguments' section of each tool, especially the properties 'type' and 'description'.
For each function call, return a json object with name and arguments within <tool_call></tool_call> XML tags as follows:
<tool_call>
{"name": <function-name>, "arguments": {"<arg-1>": "<value-1>", ...}}
</tool-call>
You should only use the tools provided to you. If you can provide a complete answer without using a tool, return your response within <response></response> tags.
After each tool call, you will receive an observation from the environment in a string.
Here are  the available tools/actions:
<tools>
%s
</tools>

"""

class ReactAgent:
    #helper functions
    def __init__(self, tools: list[Tool]):
        self.tools = tools
        # we need a way to look up tools by name
        self.tool_map = {tool.name: tool for tool in tools}
    
    def _get_tool_signatures(self) -> str:
        signatures = []
        for tool in self.tools:
            signatures.append(f"Tool Name: {tool.name}\nTool Signature: {tool.fn_signature}\n")
        return "\n".join(signatures)
    
    @staticmethod # doesn't receive an implicit first argument
    def _get_tool_calls(text: str) -> list[str]:
        """Finds and extracts the content within <tool_call>...</tool_call> tags."""
        return re.findall(r"<tool_call>(.*?)</tool_call>", text, re.DOTALL)

    
        
    

    def run(self, user_msg: str):
        # 1. Format the system prompt with tool signatures
        system_prompt = REACT_SYSTEM_PROMPT % self._get_tool_signatures()

        # 2. Build the initial chat history
        chat_history = ChatHistory()
        chat_history.append(build_prompt_structure(prompt=system_prompt, role="system"))
        chat_history.append(build_prompt_structure(prompt=user_msg, role="user"))

        max_rounds = 5
        # The ReAct loop starts here
        for i in range(max_rounds):
            completion = client.chat.completions.create(
                model=model,
                messages=chat_history
            )

            # Now, check for a final response from the LLM
            response = extract_tag_content(str(completion), 'response')


            if response.found:
                return response.content[0]
            
            thought = extract_tag_content(str(completion), 'thought')
            #tool_calls = extract_tag_content(str(completion), 'tool_call')


            tool_calls = self._get_tool_calls(str(completion))
            


            


            update_chat_history(chat_history, str(completion), 'assistant')


            # print the agent's internal thought process for debugging
            if thought.found:
                print(f"AGENT THOUGHT PROCESS: {thought.content[0]}")
            
            if tool_calls:
                # Loop through all tool calls (though our LLM will likely only do one)
                #tool_call = tool_calls.content[0]
                tool_call = tool_calls[0] # since we are now returning a list

                # Add a try block to handle potential JSON errors
                try:
                    parsed_tool_call = json.loads(tool_call)
                    tool_name = parsed_tool_call.get('name')
                    tool_args = parsed_tool_call.get('arguments', {})

                    # Execute the tool
                    tool_to_run = self.tool_map.get(tool_name)
                    if tool_to_run:
                        observation = tool_to_run.fn(**tool_args)

                        update_chat_history(chat_history, f'Observation: {observation}', 'user')
                    else:
                        print(f"Error: Tool '{tool_name}' not found")
                
                except json.JSONDecodeError as e:
                    print(f"Failed to parse tool call JSON: {e}")
                    # Add an error as observation for the agent to recover
                    update_chat_history(chat_history, f"Error: Invalid tool call JSON: {e}", 'user')
                



