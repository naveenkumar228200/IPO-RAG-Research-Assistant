from sentence_transformers import SentenceTransformer
model = SentenceTransformer("all-MiniLM-L6-v2")
##print("model load successfully")

sentence = "The company manufactures baby diapers and personal hygiene products."
embedding = model.encode(sentence)
print("\nEmbedding")
print(embedding)

print("\nembedding shape is :",embedding.shape)


sent =  [
    "The company manufactures baby diapers.",
    "The company produces hygiene products for infants.",
    "The company provides banking and financial services."
]
emb = model.encode(sent)
print("embbeding shape is : ",emb.shape)

for i,e in enumerate(emb):
    print(f"\nsentence{i+1} : ")
    print("embedding shape: ",e.shape)
    print("first 5 values: ",e[:5])

print("model Architectur:")
print(model)

print("\n tokenizer")
print(model.tokenizer)

print("\n Embedding dimension: ")
print(model.get_embedding_dimension())


print("\nPooling module: ",model[1])