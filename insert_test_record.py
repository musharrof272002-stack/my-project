from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
collection = client["simple_web_db"]["records"]

result = collection.insert_one(
    {
        "name": "Test User",
        "email": "test@example.com",
        "note": "Inserted by assistant",
    }
)

print("inserted_id=", result.inserted_id)
print("total_records=", collection.count_documents({}))
