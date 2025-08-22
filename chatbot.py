import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferMemory
from langchain.prompts import PromptTemplate

# API Key set karo
os.environ["GOOGLE_API_KEY"] = "past your api key here"  # Yaha apna API key daal do ya environment variable use karo

# Gemini model initialize karo
llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", temperature=0.7)

# Conversation memory banaye taaki chat history save ho
memory = ConversationBufferMemory()

# Custom prompt template for better Hinlish vibe
prompt = PromptTemplate(
    input_variables=["history", "input"],
    template="Arre bhai, tu mere dost hai! 😎 Ab tak ki baatein: {history}\nAb bol, kya naya sawal hai? {input}"
)

# Conversation chain banaye
conversation = ConversationChain(
    llm=llm,
    memory=memory,
    prompt=prompt,
    verbose=False  # Set True if debug karna hai
)

print("Chatbot ready hai bhai! 'exit' type karke band kar sakta hai.")
while True:
    user_input = input("Tera sawal kya hai? ")
    if user_input.lower() == "exit":
        print("Chal, milte hain bhai! 😎")
        break
    response = conversation.predict(input=user_input)
    print("Bot bolta hai:", response, "\n")