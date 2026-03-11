from math_utils import add, subtract, multiply, divide
from string_utils import reverse_string, capitalize_words, is_palindrome
from data_processing import sum_list, average_list, max_list

def run_demo():
    print(add(2, 3))
    print(subtract(5, 2))
    print(multiply(4, 3))
    print(divide(10, 2))
    
    print(reverse_string("hello"))
    print(capitalize_words("hello world"))
    print(is_palindrome("A man a plan a canal Panama"))
    
    numbers = [1, 2, 3, 4, 5]
    print(sum_list(numbers))
    print(average_list(numbers))
    print(max_list(numbers))

if __name__ == "__main__":
    run_demo()