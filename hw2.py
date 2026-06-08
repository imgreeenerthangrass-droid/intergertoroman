class RomanConverter:
    def int_to_roman(self, num: int) -> str:
        val_map = [
            (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
            (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
            (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")
        ]
        
        roman_numeral = ""
        
        for value, numeral in val_map:
            while num >= value:
                roman_numeral += numeral
                num -= value
                
        return roman_numeral

if __name__ == "__main__":
    converter = RomanConverter()
    
    try:
        user_input = int(input("Enter an integer to convert to Roman Numerals: "))
        
        if user_input <= 0:
            print("Please enter a positive integer greater than 0.")
        else:
            result = converter.int_to_roman(user_input)
            print(f"The Roman numeral equivalent for {user_input} is: {result}")
            
    except ValueError:
        print("Invalid input! Please enter a valid integer.")