
def all_scores(movies, tastes):
    # movies: one row per movie
    # tastes: one column per person

    return movies @ tastes
