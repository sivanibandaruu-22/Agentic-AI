import os
from groq import Groq
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
api_key=""

client = Groq(
    api_key=api_key
)
Text_docs=[
    "AI Healthcare Syatem",
    "AI in Education",
    "AI in FInance",
    "NLP in Healthcare",
    "NLP in Education",
]
#load the model
model=SentenceTransformer('all-MiniLM-L6-v2')
#convert encode
Doc_embeddings=model.encode(Text_docs)
print("Embeddings shape:", Doc_embeddings.shape)

#create faiss index
D=Doc_embeddings.shape[1]
index=faiss.IndexFlatL2(D)
index.add(np.array(Doc_embeddings))
#Query
query="How AI is used in HealthCare?"
query_embedding=model.encode([query])
dists, ids=index.search(np.array(query_embedding), k=2)
#Retrieved Doc
Context = ""
for inx in ids[0]:
    Context+=Text_docs[inx] + "\n"

print("Context:\n", Context)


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