from uuid import uuid4

# in-memory database
candidates_db = []

# generate unique ID
def generate_id():
    return str(uuid4())