from flask import request, jsonify
from app.repositories.movie_repository import MovieRepository


movie_repository = MovieRepository()


def add_movie_routes(app):
    @app.route("/movie/search", methods=["GET"])
    def search_movies():
        params = request.args
        title = params.get("title", "")
        cast = params.get("cast", [])
        catagory = params.get("catagory", "")
       
        if not title and not cast and not catagory:
            return jsonify({'error': 'Atleast one keyword required'}), 400
        
        movies = movie_repository.search_movies(title, cast, catagory)
        return jsonify({'data': movies, 'count': len(movies)}), 200
