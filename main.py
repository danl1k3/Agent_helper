import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse
from config import system_prompt
from call_function import available_functions, call_function
import json
import sys

# Helper func to recieve response of LLM
def print_if_verbose(args: object, response: object) -> None:
    if not response.usage:
        raise RuntimeError("No usage info. Maybe bad request")

    # Process verbose output
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")
    

def call_model(model, messages: list[dict[str, str]], temperature: int, tools: object, client: object):
    response = client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0,
            tools=available_functions,
        )
    return response

def main():

    # Get api key
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    
    if not api_key:
        raise RuntimeError("Key is not found. Try to assign it in .env. OPENROUTER_API_KEY='key'")
    
    # Client call
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    # Parser
    parser = argparse.ArgumentParser(description='agent_helper')
    parser.add_argument("user_prompt", type=str, help="You need to specify the prompt to helper")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    # Prompt params
    model = 'openrouter/free'
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]
    try:
        # Model call
        for _ in range(20):
            response = call_model(model, messages, 0, available_functions, client)
            
            # Getting the result
            print_if_verbose(args, response)
            message = response.choices[0].message
            messages.append(message)
        
            if not message.tool_calls:
                print("Final response:\n", response.choices[0].message.content)
                break
           
            for tool_call in message.tool_calls:
                result_message = call_function(tool_call, verbose=args.verbose)
                if args.verbose:
                    print(f"-> {result_message['content']}")
                messages.append(result_message)
        else:
            print("ran out of iterations")
            sys.exit(1)

    except Exception as e:
             print(f"Error: {e}")
    
if __name__ == "__main__":
    main()

