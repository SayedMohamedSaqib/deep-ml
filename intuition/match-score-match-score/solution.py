
def match(taste, movie):
    # taste: how much you like each genre [action, romance, horror, comedy]
    # movie: how much of each genre the movie has

    score = 0

    for i in range(len(movie)):
        score += taste[i] * movie[i]

    return score
