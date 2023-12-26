from data.movie_data import MOVIE_DATA

class MovieRepository():
    def get_movies(self):
        return MOVIE_DATA
    
    def valid_movie(self, movie_id):
        for movie in MOVIE_DATA:
            if movie['id'] == movie_id:
                return True
        return False

    def search_movies(self, title, cast, catagory):
        result = []
        for movie in MOVIE_DATA:
            if title:
                if movie['title'] == title:
                    result.append(movie)
            elif catagory:
                if movie['catagory'] == catagory:
                    result.append(movie)
            elif cast:
                if cast in movie['cast']:
                    result.append(movie)
            result = sorted(result, key= lambda x:x['title'], reverse=False)
        return result
    
    def get_favourites(self, favourite_ids):
        result = []
        
        if not favourite_ids:
            return result
        
        for movie in MOVIE_DATA:
            if movie["id"] in favourite_ids:
                result.append(movie["title"])
        return result
