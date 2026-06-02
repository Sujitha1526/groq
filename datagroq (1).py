#Gradio with Groq Chat application
# pip install gradio groq

import os
from groq import Groq
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np


Groq.api_key = "enter_your_groq_api_key_here"

client = Groq(api_key=os.environ.get("groq_api_key"))

text_docs=[
    "Ai healthcare system",
    "Ai in education",
    "Ai in finance",
    "NLP in healthcare",
    "NLP in education"
]

#load the model
model=SentenceTransformer('all-MiniLM-L6-v2')

#convert encode
Doc_embeddings=model.encode(text_docs)
print("Embeddings shape:", Doc_embeddings.shape)

#create faiss index
D=Doc_embeddings.shape[1]
index=faiss.IndexFlatL2(D)
index.add(np.array(Doc_embeddings))
#query
query="What are the applications of Ai in healthcare?"
query_embedding=model.encode([query])
dists,ids=index.search(np.array(query_embedding),k=2)
#retrieve doc
Context=""

for inx in ids[0]:
    Context+=text_docs[inx] + "\n"
print("Context:\n", Context)

    # Groq response
response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {
            "role": "system",
            "content": """
            {Context}
            """
        },
        {
            "role": "user",
            "content": query 
        }
    ]
)