from uuid import uuid4

class Movies():
    def __init__(self, title, cast, catagory, release_date, budget):
        self.id = str(uuid4())
        self.title = title
        self.cast = cast
        self.catagory = catagory
        self.release_date = release_date
        self.budget = budget