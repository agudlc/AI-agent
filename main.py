import sys
import os
import time
from google import genai
from dotenv import load_dotenv
from google.genai import types
from prompts import system_prompt
from functions.call_function import available_function, call_function

def main():
    if len(sys.argv) < 2:
        print("Prompt not provided")
        sys.exit(1)
    isVerbose = len(sys.argv) > 2 and sys.argv[2] == "--verbose"
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    user_prompt = sys.argv[1]
    config=types.GenerateContentConfig(
        tools=[available_function], system_instruction=system_prompt
    )
    messages = [types.Content(role="user", parts=[types.Part(text=user_prompt)])]
    for _ in range(20):
        response = client.models.generate_content(model="gemini-2.5-flash", contents=messages, config=config)
        if response.usage_metadata is None:
            raise RuntimeError("response failed")
        if response.candidates:
            for candidate in response.candidates:
                if candidate.content:
                    messages.append(candidate.content)
        metadata = response.usage_metadata
        if response.function_calls:
            function_results = []
            for call in response.function_calls:
                try:
                    function_call_result = call_function(call, isVerbose)
                    if not function_call_result.parts or not function_call_result.parts[0].function_response or not function_call_result.parts[0].function_response.response:
                        raise Exception(f"No response from call {call}")
                    function_results.append(function_call_result.parts[0])
                    if isVerbose:
                        print(f"-> {function_call_result.parts[0].function_response.response}")
                except Exception as e:
                    raise Exception(f"Error calling function {call}, error: {e}")
            messages.append(types.Content(role="user", parts=function_results))
            time.sleep(2)
            if _ == 20:
                print(f"Error: Out of range, too many iterations")
                sys.exit(1)
        else:
            print(f"Response:\n{response.text}")
            break
            
        if isVerbose:
            print(f"User prompt: {user_prompt}")
            print(f"Prompt tokens: {metadata.prompt_token_count}")
            print(f"Response tokens: {metadata.candidates_token_count}")


if __name__ == "__main__":
    main()
