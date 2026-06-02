#embedding text
#pip install sentence-transformers
from sentence_transformers import SentenceTransformer
#load the model 
model=SentenceTransformer('all-MiniLM-L6-v2')

input_text=[
    "This is the sample text to be embedded"
    "I love programming in python"
    "Python is easy language"
]
#convert the input to embeddings.
embeddings=model.encode(input_text)
print("Embeddings Shape:", embeddings.shape)
print(embeddings)
#pip install scikit-learn
from sklearn.metrics.pairwise import cosine_similarity

similarity_data = cosine_similarity(
    [embeddings[0]],    #Query embedding (first sentence)
    embeddings[1:]      #Compare with rest of the embeddings.
)
print("Similarity Scores:", similarity_data)

#1.load the text data from the file
#2.Convert the Text data to Tokenizer
#3.Model Training(Generate embeddings) Vector database
#4.Vector stored in database(Mongodb, Postgres, pinecone, Weaviate,etc.)
#5.Similarity Search