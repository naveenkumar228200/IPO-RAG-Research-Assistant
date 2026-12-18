import chromadb

# Connect to existing database
client = chromadb.PersistentClient(
    path="vectorstore/swara_db"
)

# Access collection
collection = client.get_collection(
    name="swara_drhp"
)

# Get all stored records
result = collection.get(
    include=["documents", "metadatas", "embeddings"]
)

print("Total records:", collection.count())

for i in range(len(result["ids"])):
    print("\nID:", result["ids"][i])
    print("Document:", result["documents"][i])
    print("Metadata:", result["metadatas"][i])
    print("Embedding dimensions:", len(result["embeddings"][i]))