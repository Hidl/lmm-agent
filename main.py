import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions
from call_function import call_function

def main():
    # initialize environment variables
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    # get user prompt from command line argument
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    client = genai.Client(api_key=api_key)
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    
    for i in range(5):
    
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                tools = [available_functions],
                system_instruction = system_prompt, 
                temperature = 0
            )
        )

        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)

        if response.usage_metadata == None:
            raise RuntimeError("Usage metadata is None. Cannot retrieve token counts.")

        if response.function_calls:
            result_list = []
            for function_call in response.function_calls:
                function_call_result = call_function(function_call, verbose=args.verbose)
                if function_call_result.parts is None:
                    raise Exception("Function call result has no parts.")
                if function_call_result.parts[0].function_response is None:
                    raise Exception("Function response is None.")
                if function_call_result.parts[0].function_response.response is None:
                    raise Exception("Function response result is None.")
                result_list.append(function_call_result.parts[0])
                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
            messages.append(types.Content(role="user", parts=result_list))
        else:
            if args.verbose:
                print(
                    f"User prompt: {args.user_prompt}",
                    f"Prompt tokens: {response.usage_metadata.prompt_token_count}",
                    f"Response tokens: {response.usage_metadata.candidates_token_count}",
                    sep = "\n"
                )
            print(f"Response: {response.text}")
            break
        
        if i == 5 - 1:
            exit("Reached maximum number of iterations without a final response.", _ExitCode=1)

if __name__ == "__main__":
    main()
