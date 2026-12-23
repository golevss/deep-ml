def encode(color, all_colors):
    result = []

    for c in all_colors:
        if c == color:
            result.append(1)
        else:
            result.append(0)

    return result