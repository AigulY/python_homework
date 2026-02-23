# Task 1: hello
def hello():
    return "Hello!"

# Task 2: greet
def greet(name):
    return (f"Hello, {name}!")

# Task 3: calculator
def calc(a, b, operation="multiply"):
    try:
        if operation == "add":
            return a + b
        elif operation == "subtract":
            return a - b
        elif operation == "multiply":
            return a * b
        elif operation == "divide":
            return a / b
        elif operation == "modulo":
            return a % b
        elif operation == "int_divide":
            return a // b
        elif operation == "power":
            return a ** b
        else:
            return "Error: invalid operation"
    except ZeroDivisionError:
        return "You can't divide by 0!"
    except TypeError:
        return "You can't multiply those values!"
    
# Task 4: data type conversion
def data_type_conversion(value, to_type):
    try:
        if to_type == "int":
            return int(value)
        elif to_type == "float":
            return float(value)
        elif to_type == "str":
            return str(value)
        else:
            return "Error: invalid type"
    except ValueError:
        return (f"You can't convert {value} into a {to_type}.")
        
# Task 5: test grade
def grade(*args):
    try:
        average = sum(args) / len(args)
        if average >= 90:
            return "A"
        elif average >= 80:
            return "B"
        elif average >= 70:
            return "C"
        elif average >= 60:
            return "D"
        else:
            return "F"
    except Exception:
        return "Invalid data was provided."
    
# Task 6: repeat using For Loop
def repeat(string, count):
    result = ""
    for _ in range(count):
        result += string
    return result

# Task 7: student scores
def student_scores(mode, **kwargs):
    if mode == "mean":
        return sum(kwargs.values()) / len (kwargs)
    elif mode == "best":
        best_student = max(kwargs, key=kwargs.get)
        return best_student
    else:
        return "Invalid mode"
    
# Task 8: titleize
def titleize(text):
    small_words = {"and", "is", "or", "the", "a", "an", "in", "on", "at", "to", "for", "but", "of"}
    words = text.split()

    for i, word in enumerate(words):
        if i == 0 or i == len(words) - 1:
            words[i] = word.capitalize()
        else:
            if word in small_words:
                words[i] = word.lower()
            else:
                words[i] = word.capitalize()
    return " ".join(words)

# Task 9: hangman
def hangman(secret, guess):
    result = ""
    for letter in secret:
        if letter in guess:
            result += letter
        else:
            result += "_"
    return result

# Task 10: pig latin
def pig_latin(text):
    vowels = "aeiou"
    words = text.split()
    result = []

    for word in words:
        if word[0] in vowels:
            result_word = word + "ay"
        elif word.startswith("qu"):
            result_word = word[2:] + "quay"
        else:
            index = 0
            while index < len(word) and word[index] not in vowels:
                if word[index:index+2] == "qu":
                    index += 2
                else:
                    index += 1
            result_word = word[index:] + word[:index] + "ay"
        result.append(result_word)
    return " ".join(result)