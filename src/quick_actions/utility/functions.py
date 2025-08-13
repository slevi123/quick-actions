find_first = lambda x, cond: next((value for value in x if cond(value)), None)
