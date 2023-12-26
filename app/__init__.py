from flask import Flask
from app.routes.movie_routes import add_movie_routes
from app.routes.user_routes import add_user_routes


app = Flask(__name__)

add_user_routes(app)
add_movie_routes(app)