from app.models.user import User
from flask import request, jsonify
from app.repositories.user_repository import UserRepository
from app.repositories.movie_repository import MovieRepository
from data.user_data import USER_DATA
from data.movie_data import MOVIE_DATA

user_repository = UserRepository()
movie_repository = MovieRepository()


def add_user_routes(app):
    @app.route("/user/register", methods=["POST"])
    def register():
        body = request.json
        name = body.get("name", "")
        email = body.get("email", "")
        
        if not name and not email:
            return jsonify({'error': 'Both name and email are required'}), 400
        
        new_user = User(name, email)
        user_repository.add_user(new_user)
        return jsonify({'message': 'User registered successfully'}), 201


    @app.route("/user/add-favourite", methods=["POST"])
    def add_favourites():
        body = request.json
        user_id = body.get("user_id", "")
        movie_id = body.get("movie_id", "")

        if not user_id or not movie_id:
            return jsonify({'error':'Both IDs are required'}), 400
        
        valid_movie = movie_repository.valid_movie(movie_id)
        if not valid_movie:
            return jsonify({"error":"invalid movie"}), 404
        valid_user = user_repository.valid_user(user_id)
        if not valid_user:
            return jsonify({'error':'User not found'}), 404
        
        favorite_added = user_repository.add_favourite(movie_id, user_id)
        if not favorite_added:
            return jsonify({'message':'Movie already favorite added'}), 400
        return jsonify({'message':'Movie favorite added'}), 200
        

    @app.route("/user/remove-favourite", methods=["POST"])
    def remove_favourites():
        body = request.json
        user_id = body.get("user_id", "")
        movie_id = body.get("movie_id", "")
        
        if not user_id or not movie_id:
            return jsonify({'error':'Both IDs are required'}), 400
        
        valid_movie = movie_repository.valid_movie(movie_id)
        if not valid_movie:
            return jsonify({"error":"invalid movie"}), 404
        valid_user = user_repository.valid_user(user_id)
        if not valid_user:
            return jsonify({'error':'User not found'}), 404
        
        favorite_removed = user_repository.remove_favourite(movie_id, user_id)
        if not favorite_removed:
            return jsonify({'error':'Favourite not added'}), 400
        return jsonify({'message':'Favourite removed'}), 200


    @app.route("/user/details", methods=["GET"])
    def get_details():
        params = request.args
        user_id = params.get("user_id", "")

        if not user_id:
            return jsonify({'error': 'User ID required'}), 400
        
        valid_user = user_repository.valid_user(user_id)
        if not valid_user:
            return jsonify({'error':'User not found'}), 404
        
        user_details = user_repository.get_details(user_id)
        user_favourties = movie_repository.get_favourites(user_details["favourites"])

        return jsonify({'user': user_details, 'favorites': user_favourties}), 200