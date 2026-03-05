import google.generativeai as genai

# Configure the Gemini API Key (Replace with your API key)
genai.configure(api_key="AIzaSyCPh4VU0sXiuuoWimuwsCMBIk1lm3SfwSE")

# Function to interact with the Gemini model
def chatbot_response(user_input):
    try:
        # Initialize the model
        model = genai.GenerativeModel("gemini-1.5-flash")

        # Generate a response
        response = model.generate_content(user_input)

        return response.text  # Return the response
    except Exception as e:
        return f"Error: {e}"

# Run chatbot in terminal
if __name__ == "__main__":
    print("Chatbot is running! Type 'exit' to quit.")
    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            print("Chatbot: Goodbye!")
            break
        response = chatbot_response(user_input)
        print(f"Chatbot: {response}")