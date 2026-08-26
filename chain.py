from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.output_parsers import StrOutputParser

# 1. Prompt template — a shape with a placeholder
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    ("human", "{question}"),
])

# 2. The model — your local Llama via Ollama
llm = ChatOllama(model="llama3.1:8b", temperature=0)

# 3. Output parser — clean string output
parser = StrOutputParser()

# The chain: pipe the pieces together
chain = prompt | llm | parser

# Run it
result = chain.invoke({"question": "What is the capital of Japan?"})
print(result)
