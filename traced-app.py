
from langchain_openai import ChatOpenAI

# 1. Initialize the OpenAI model using LangChain
llm = ChatOpenAI(model="gpt-4o-mini")

# 2. Define three different prompts
prompts = [
    "What is Artificial Intelligence? Explain in 2 sentences.",

    "Explain LangChain and LangSmith. Give me 5 practical uses.",

    """Explain how a Retrieval Augmented Generation (RAG)
    application works. Describe its architecture, the role
    of embeddings, vector databases, retrieval and an LLM.
    Give a simple real-world example."""
]

# 3. Send each prompt to the AI and print its response
for i, prompt in enumerate(prompts, start=1):

    print(f"\n========== RUN {i} ==========")
    print("Prompt:", prompt)

    response = llm.invoke(prompt)

    print("\nAI Response:")
    print(response.content)

    print("\n============================")
