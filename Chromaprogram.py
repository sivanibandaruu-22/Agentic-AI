#pip install chromadb
import chromadb 
from groq import Groq
import os

#set GROQ_API_KEY=""
#api_key=""
#client = Groq(api_key=api_key)
client = Groq(
    api_key=os.environ.get("GROQ_API_KEY")
)
#create a ChromaDB client
Clientdbs=chromadb.PersistentClient(path="./chroma_dbs")
#create a collection
collection=Clientdbs.get_or_create_collection(
    name="my_collection"
)
#Add data to the collections
collection.add(
    documents=[
        "Python with AI improvements Productivity",
        "ML,DLM Predicts the diseases",
        "NLP in Healthcare"
    ],
    ids=["1","2","3"],
    metadatas=[
        {"source": "source1"},
        {"source": "source2"},
        {"source": "source3"}
    ]
)
#Query the collections
query="How AI is used in healthcare?"
results=collection.query(
    query_texts=[query],
    n_results=2
)
print("Query Results:\n")
Context="/n".join(results['documents'][0])
print(Context)

response=client.chat.completions.create(
    model="llama-3.3-70b-versatile", 
    messages= [
        {
            "role" : "system",
            "content" : f"""
            Use this context:
            {Context}
            """
        },
        {
            "role" : "user",
            "content" :query
        }
    ]
)
print("\n AI response:\n")
print(response.choices[0].message.content)