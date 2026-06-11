from pymongo import MongoClient

Client = MongoClient("mongodb+srv://Manal:Manal@cluster0.anxau7j.mongodb.net/?appName=Cluster0")

db= Client("flask_db")
# collection

products= db["products"]
orders= db["orders"]
