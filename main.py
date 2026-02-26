import argparse
import os
from prompts import system_prompt
from call_function import available_functions, call_function
from dotenv import load_dotenv
from google import genai
from google.genai import types


def main():
    parser = argparse.ArgumentParser(description="AI Code Assistant")
    parser.add_argument("user_prompt", type=str, help="Prompt to send to Gemini")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY environment variable not set")

    client = genai.Client(api_key=api_key)
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    if args.verbose:
        print(f"User prompt: {args.user_prompt}\n")

    generate_content(client, messages, args.verbose)

def generate_content(client, messages, verbose):
    for i in range(20):
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                system_instruction=system_prompt,
                temperature=0,
                tools=[available_functions],
            ),
        )

        # 1) Add candidates (model messages) to conversation history
        if not response.candidates:
            raise RuntimeError("Gemini response had no candidates")

        for cand in response.candidates:
            if cand.content:
                messages.append(cand.content)

        # 2) If there are NO function calls, we’re done
        function_calls = response.function_calls
        if not function_calls:
            print("Final response:")
            print(response.text)
            return

        # 3) Otherwise, call requested tools and collect their Part results
        function_responses = []

        for fc in function_calls:
            function_call_result = call_function(fc, verbose=verbose)

            if not function_call_result.parts:
                raise RuntimeError("Function call result has no parts")

            fr = function_call_result.parts[0].function_response
            if fr is None:
                raise RuntimeError("Function call result part has no function_response")

            if fr.response is None:
                raise RuntimeError("FunctionResponse.response is None")

            # store the Part (not the whole Content)
            function_responses.append(function_call_result.parts[0])

            if verbose:
                print(f"-> {fr.response}")

        # 4) Append tool results back into the conversation
        messages.append(types.Content(role="user", parts=function_responses))

    # If we get here, the model never finished
    print("Error: maximum iterations reached without a final response.")
    raise SystemExit(1)


if __name__ == "__main__":
    main()
