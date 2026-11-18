def scores(movies, taste):
    # movies: the catalogue (a numpy array), one row per movie: how much of each genre it has
    # taste: how much you like each genre (a numpy array), the same genres in the same order
    # return how much you'll enjoy each movie: one score per movie

    n_movies = len(movies)
    n_taste = len(taste)
    result = []

    for i in range(n_movies):
        movie_score = 0
        for j in range(n_taste):
            movie_score += movies[i][j] * taste[j]
        result.append(movie_score)

    return result

