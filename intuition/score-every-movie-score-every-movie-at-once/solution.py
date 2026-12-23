
def scores(movies, taste):
    # movies: one row per movie, one column per genre
    # taste: your preference for each genre

    score = []

    for movie in movies:
        score.append(movie @ taste)

    return score
