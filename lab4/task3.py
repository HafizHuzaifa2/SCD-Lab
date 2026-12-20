
def flatten_list(data):
    result = []

    for i in data:
        if isinstance(i, list):
            result.extend(flatten_list(i))
        else:
            result.append(i)

    return result


nested_list = [1, [2, [3, 4], 5]]

print(flatten_list(nested_list))
