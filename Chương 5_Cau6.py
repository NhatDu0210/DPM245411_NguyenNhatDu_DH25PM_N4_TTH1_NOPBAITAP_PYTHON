# Câu 6: Trích lọc số âm trong chuỗi 
import re
def NegativeNumbersInStrings(input_str):
    pattern = r'-\d+'
    matches = re.findall(pattern, input_str)
    negative_numbers = [int(num) for num in matches]
    return negative_numbers