from llmproxy import LLMProxy

proxy = LLMProxy()

response = proxy.generate(
    model="gpt-4.1-mini",
    system="""
            You are a helpful teaching assistant for CS11, an introductory 
            computer science course at Tufts University. Use the course 
            materials to answer questions accurately.
            """,
    query="What data structures does the Ye Old Strings assignment expect me to use?",
    session_id="cs11-rag",
    rag_usage=True,
    rag_threshold=0.5,
    rag_k=10,
)

print(response)