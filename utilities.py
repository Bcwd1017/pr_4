def calculate_average(numbers):
    """Повертає середнє арифметичне списку чисел"""
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

def find_max(numbers):
    """Повертає найбільше число у списку"""
    if not numbers:
        return None
    return max(numbers)
