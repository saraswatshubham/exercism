def square(number):
    if number < 1 or number > 64:
        raise ValueError("square must be between 1 and 64")
        return
    else:
        return 2**(number - 1)


def total():
    total_grains = 0
    for i in range(1,65):
        squared_value = square(i)
        total_grains += squared_value
    return total_grains


