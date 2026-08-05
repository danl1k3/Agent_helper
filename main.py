import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse
from config import system_prompt

def print_response(args: object, response: object) -> None:
    if not response.usage:
        raise RuntimeError("No usage info. Maybe bad request")
    
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")
        print(f"Response:\n{response.choices[0].message.content}")
    else:
        print(response.choices[0].message.content)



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
        {"role": "system", "content": system_prompt}
        {"role": "user", "content": args.user_prompt},
    ]

    # Model call
    response = client.chat.completions.create(
            model=model,
            messages=messages
    )
    
    # Printing the result
    print_response(args, response)
    
if __name__ == "__main__":
    main()
