# import os
# from dotenv import load_dotenv
# from langchain_google_genai import ChatGoogleGenerativeAI
# from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
# from langchain_core.messages import HumanMessage, AIMessage
# from langchain_core.output_parsers import StrOutputParser

# # 1. Load API Key
# load_dotenv()

# # 2. Initialize Gemini LLM
# # llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.7)
# llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

# # 3. Create a Chat Prompt Template with Memory Placeholder
# prompt = ChatPromptTemplate.from_messages([
#     ("system", "You are a helpful and friendly AI assistant. Keep your answers short and clear."),
#     MessagesPlaceholder(variable_name="chat_history"),
#     ("human", "{user_input}")
# ])

# # 4. Output Parser & Chain
# parser = StrOutputParser()
# chain = prompt | llm | parser

# # 5. Initialize an empty list to store conversation memory
# chat_history = []

# print("Chatbot is ready! Type 'exit' to stop.\n")

# # 6. Start a continuous chat loop
# while True:
#     user_text = input("You: ")
    
#     # Exit condition
#     if user_text.lower() == "exit":
#         print("Goodbye!")
#         break
    
#     # Get response from AI by passing both chat_history and new input
#     ai_response = chain.invoke({
#         "chat_history": chat_history,
#         "user_input": user_text
#     })
    
#     print(f"AI: {ai_response}\n")
    
#     # 7. Save the current conversation to memory (chat_history)
#     chat_history.append(HumanMessage(content=user_text))
#     chat_history.append(AIMessage(content=ai_response))

import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

llm=ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

prompt=ChatPromptTemplate.from_messages([
    ("system","You are a helpful and friendly AI assistant. Keep your answer short and clear."),
     MessagesPlaceholder(variable_name="chat_history"),
    ("human","{user_input}")
])

parser =StrOutputParser()
chain=prompt|llm|parser

chat_history=[]
print("Chatbot is ready! Type 'exit' to stop.\n")

while True:
    user_text=input("You: ")

    if user_text.lower()=="exit":
        print("Goodbye!")
        break
    ai_response=chain.invoke({
        "chat_history":chat_history,
        "user_input":user_text
    })

    print(f"AI: {ai_response}\n")

    chat_history.append(HumanMessage(content=user_text))
    chat_history.append(AIMessage(content=ai_response))