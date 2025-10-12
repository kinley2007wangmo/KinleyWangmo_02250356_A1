import urllib.request

# Function 1: Perfect Number Sum Calculator

def is_perfect(num):
    """Check if a number is perfect."""
    if num < 2:
        return False
    divisors_sum = 1
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            divisors_sum += i
            if i != num // i:
                divisors_sum += num // i
    return divisors_sum == num

def perfect_number_sum():
    """Calculate sum of perfect numbers within a range."""
    try:
        start = int(input("Enter start of range: "))
        end = int(input("Enter end of range: "))
        if start > end:
            print("Start must be less than or equal to end.")
            return
        total = sum(n for n in range(start, end + 1) if is_perfect(n))
        print(f"Sum of perfect numbers between {start} and {end} = {total}")
    except ValueError:
        print("Invalid input! Please enter integers only.")


# Function 2: Weight Unit Converter

def weight_converter():
    """Convert weight between kilograms and pounds."""
    try:
        value = float(input("Enter the weight value: "))
        direction = input("Enter 'K' for Kg→Pounds or 'P' for Pounds→Kg: ").upper()
        if direction == 'K':
            result = round(value * 2.205, 2)
            print(f"{value} kilograms = {result} pounds")
        elif direction == 'P':
            result = round(value * 0.4536, 2)
            print(f"{value} pounds = {result} kilograms")
        else:
            print("Invalid input! Please enter 'K' or 'P'.")
    except ValueError:
        print("Invalid weight! Please enter a numeric value.")


# Function 3: Vowel Counter

def vowel_counter():
    """Count vowels in a string."""
    text = input("Enter a string: ")
    vowels = "aeiouAEIOU"
    count = sum(1 for char in text if char in vowels)
    print(f"Number of vowels: {count}")


# Function 4: Average and Range Finder

def average_and_range():
    """Find average and range of user-entered numbers."""
    try:
        n = int(input("How many numbers will you enter? "))
        if n <= 0:
            print("Number of elements must be positive.")
            return
        numbers = []
        for i in range(n):
            num = float(input(f"Enter number {i+1}: "))
            numbers.append(num)
        avg = sum(numbers) / n
        rng = max(numbers) - min(numbers)
        print(f"Average: {round(avg, 2)}, Range: {round(rng, 2)}")
    except ValueError:
        print("Invalid input! Please enter numeric values only.")


# Function 5: String Reverser with Word Count

def reverse_string_count_words():
    """Reverse a string and count words."""
    text = input("Enter a string: ")
    reversed_text = text[::-1]
    word_count = len(text.split())
    print(f"Reversed string: {reversed_text}")
    print(f"Word count: {word_count}")


# Function 6: Specific Word Counter in Text File

def specific_word_counter():
    """Count occurrences of specific words in a text file."""
    words_to_count = ["is", "are", "has", "have"]
    try:
        url = "https://gist.githubusercontent.com/konrados/a1289ade329ac6f4598ebf5ee3dbcb3c/raw"
        response = urllib.request.urlopen(url)
        text = response.read().decode()
        text_words = text.lower().split()
        for word in words_to_count:
            count = text_words.count(word)
            print(f"'{word}': {count}")
    except Exception as e:
        print(f"Error fetching the file: {e}")

# Main Program Loop

def main():
    while True:
        print("\nSelect a function (1-6):")
        print("1. Calculate sum of perfect numbers")
        print("2. Convert weight units")
        print("3. Count vowels in string")
        print("4. Find average and range of numbers")
        print("5. Reverse string and count words")
        print("6. Count specific words in text file")
        print("0. Exit program")

        choice = input("Enter your choice: ")
        if choice == "1":
            perfect_number_sum()
        elif choice == "2":
            weight_converter()
        elif choice == "3":
            vowel_counter()
        elif choice == "4":
            average_and_range()
        elif choice == "5":
            reverse_string_count_words()
        elif choice == "6":
            specific_word_counter()
        elif choice == "0":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter a number between 0 and 6.")

        again = input("Would you like to try another function? (y/n): ").lower()
        if again != 'y':
            print("Exiting program. Goodbye!")
            break


if __name__ == "__main__":
    main()
