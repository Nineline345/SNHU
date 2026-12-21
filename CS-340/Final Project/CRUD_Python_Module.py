# Example Python Code to Insert a Document 

from pymongo import MongoClient 
from bson.objectid import ObjectId 

class AnimalShelter(object): 
    """ CRUD operations for Animal collection in MongoDB """ 

    def __init__(self, username=None, password=None):
        # Initializing the MongoClient. This helps to access the MongoDB 
        # databases and collections. This is hard-wired to use the aac 
        # database, the animals collection, and the aac user. 
        # 
        # You must edit the password below for your environment. 
        # 
        # Connection Variables 
        # 
        USER = username
        PASS = password
        # USER = 'aacuser' (OLD USERNAME)
        # PASS = 'SNHUCS340HG' (OLD PASSWORD)
        HOST = 'localhost' 
        PORT = 27017 
        DB = 'aac' 
        COL = 'animals' 
        # 
        # Initialize Connection 
        # 
        self.client = MongoClient(
            host=HOST,
            port=PORT,
            username=USER,
            password=PASS,
            authSource='admin'
        )
        self.database = self.client['%s' % (DB)] 
        self.collection = self.database['%s' % (COL)] 

    # Create a method to return the next available record number for use in the create method
            
    # Complete this create method to implement the C in CRUD. 
    def create(self, data):
        """Insert a document into the animals collection."""

        if not isinstance(data, dict) or not data:
            return False

        try:
            result = self.collection.insert_one(data)
            return result.acknowledged

        except Exception as e:
            print("Error inserting document:", e)
            return False

    # Create method to implement the R in CRUD.
    def read(self, query):
        """Find matching documents and return them as a list."""

        if not isinstance(query, dict):
            return []

        try:
            results = self.collection.find(query)
            return list(results)

        except Exception as e:
            print("Error reading documents:", e)
            return []
    
    # Update method to implement the U in CRUD.
    def update(self, query, new_values):
        """Update matching documents and return the modified count."""

        if not isinstance(query, dict) or not query:
            return 0

        if not isinstance(new_values, dict) or not new_values:
            return 0

        try:
            result = self.collection.update_many(
                query,
                {"$set": new_values}
            )
            return result.modified_count

        except Exception as e:
            print("Error updating documents:", e)
            return 0

    # Delete method to implement the D in CRUD.
    def delete(self, query):
        """Delete matching documents and return the deleted count."""

        if not isinstance(query, dict) or not query:
            return 0

        try:
            result = self.collection.delete_many(query)
            return result.deleted_count

        except Exception as e:
            print("Error deleting documents:", e)
            return 0
