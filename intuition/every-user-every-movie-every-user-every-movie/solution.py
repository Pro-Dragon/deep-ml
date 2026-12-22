def all_scores(movies, tastes):
    # movies: the catalogue (a numpy array), one row per movie: how much of each genre it has
    # tastes: everyone's tastes (a numpy array), one column per person: tastes[:, j] is how much person j likes each genre
    # return a table: one row per movie, one column per person, each cell how much that person will enjoy that movie
    print(movies.shape)
    tastes = list(zip(*tastes))
    result = [
        [sum(a * b for a, b in zip(row_a, col_b)) for col_b in tastes]
        for row_a in movies
    ]
    return result

