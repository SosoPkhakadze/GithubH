def sum_list(numbers):
    return sum(numbers)

def average_list(numbers):
    if numbers:
        return sum(numbers) / len(numbers)
    return 0

def max_list(numbers):
    if numbers:
        return max(numbers)
    return None