# Example Python Code to Insert a Document 

from pymongo import MongoClient 
from bson.objectid import ObjectId 

class AnimalShelter(object): 
    """ CRUD operations for Animal collection in MongoDB """ 

    def __init__(self, username, password): 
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
        HOST = 'localhost' 
        PORT = 27017 
        DB = 'aac' 
        COL = 'animals' 
        # 
        # Initialize Connection 
        # 
        self.client = MongoClient('mongodb://%s:%s@%s:%d' % (USER,PASS,HOST,PORT)) 
        self.database = self.client['%s' % (DB)] 
        self.collection = self.database['%s' % (COL)] 

    # Create a method to return the next available record number for use in the create method
            
    # Complete this create method to implement the C in CRUD. 
    def create(self, data):
        
        if data is None:
            raise Exception("Nothing to save, because data parameter is empty")
            
        # some valdation for the dict to be none empty
        if not isinstance(data, dict) or len(data) == 0:
            print("create() error: data can't be empty an dictionary")
            return False
        
        try:
            # Do the insert and store the results there
            result = self.database.animals.insert_one(data)  # data should be dictionary    
            # return true if MongoDB acknowledged the insert, else do false
            return result.acknowledged
        except Exception as e:
            print(f"An error has occured in create(): {e}") 
            return False 
             

    # Create method to implement the R in CRUD.
    def read(self, query):
        # need to query for docs in the animals collection.
        if query is None:
            query = {}
            
        try:
            cursor = self.database.animals.find(query)
            return list(cursor)
        except Exception as e:
            print(f"An error has occured in read(): {e}")
            return [] 
        
        
    # Update method to implement the U in CRUD.    
    def update(self, query, new_values, many=False):
        # query should be a dictionary to match docs
        # new_values should be a dictionary of fields to update
        # many = False uses update_one, many = True uses update_many
        
        if query is None or not isinstance(query, dict):
            print("update() error: query must be a dictionary")
            return 0
            
        if new_values is None or not isinstance(new_values, dict) or len(new_values) == 0:
            print("update() error: new_values must be non empty dictionary")
            return 0
        
        try:
            # wrap the new values in $set so only the specific fields are updated
            update_doc = {"$set": new_values}
            
            if many:
                result = self.database.animals.update_many(query, update_doc)
            else:
                result = self.database.animals.update_one(query, update_doc)
                
            # return the number of docs that were modified
            return result.modified_count
        except Exception as e:
            print(f"An error has occurred in update(): {e}")
            return 0
    
    
    # Delete method to implement the D in CRUD
    def delete(self, query, many=False):
        # many = False uses delete_one, if True uses delete_many
        
        if query is None or not isinstance(query, dict):
            print("delete() error: query must be a dictionary")
            return 0
        try:
            if many:
                result = self.database.animals.delete_many(query)
            else:
                result = self.database.animals.delete_one(query)
                
            
            # return the number of documents that were deleted
            return result.deleted_count
        except Exception as e:
            print(f"An error has occurred in delete(): {e}")
            return 0