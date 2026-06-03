

def romanizer(numbers):
    # Mapping of Arabic numerals to Roman numerals in descending order
    roman_mapping = [
        (1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'),
        (100, 'C'),  (90, 'XC'),  (50, 'L'),  (40, 'XL'),
        (10, 'X'),   (9, 'IX'),   (5, 'V'),   (4, 'IV'),
        (1, 'I')
    ]
    
    result = []
    
    for num in numbers:
        roman_numeral = []
        for value, symbol in roman_mapping:
            # Append the symbol and subtract the value while num is large enough
            while num >= value:
                roman_numeral.append(symbol)
                num -= value
        # Combine the symbols into a single string for this number
        result.append("".join(roman_numeral))
        
    return result
def main():
    print(romanizer([1, 4, 9, 58, 1994]))

main()