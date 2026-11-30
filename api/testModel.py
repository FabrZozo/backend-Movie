from database import SessionLocal
from model import Movie ,Link,Rating,Tag


db=SessionLocal()

movies = db.query(Movie).limit(10).limit(10)

for movie in movies:
    print(f"ID: {movie.movieId}, Titre: {movie.title}, genres : {movie.genres}")

movies2= db.query(Movie).filter(Movie.genres.like("%Comedy%")).limit(10)

for movie in movies2:
    print(f"ID: {movie.movieId}, Titre: {movie.title}, genres : {movie.genres}")



