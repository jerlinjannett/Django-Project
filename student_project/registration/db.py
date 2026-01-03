from pymongo import MongoClient

client = MongoClient("mongodb+srv://jerlin:jesus6373@cluster0.iex81d2.mongodb.net/")
db = client["student_db"]
collection = db["students"]
