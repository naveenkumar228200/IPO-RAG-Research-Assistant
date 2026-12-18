import chromadb
client = chromadb.PersistentClient(
    path = "vectorstore/swars_db"

)

collection = client.get_or_create_collection(
    name = "swara_drhp",
    metadata = {"hnsw:space":"cosine"}
)
print("collection created successfully")