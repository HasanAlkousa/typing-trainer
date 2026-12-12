"""
This module provides functions for reading files, comparing user input with sentences, 
and calculating typing accuracy and speed.
"""
import time
from operator import itemgetter

def read_file(current_file):
    """Reads the specified file and returns its content as a list of lines."""
    with open(current_file, "r", encoding='UTF-8') as file:
        return file.readlines()

def give_sentences(current_file):
    """Reads the file and returns a list of non-empty, stripped lines (sentences)."""
    lines = read_file(current_file)
    sentences = []
    for line in lines:
        stripped_line = line.strip()
        if stripped_line:
            sentences.append(stripped_line)
    return sentences

def count_incorrect_letters(incorrect_letters): #incorrect_letters är en lista av felaktiga bokstäver 
    """Counts occurrences of each incorrect letter in the input list."""
    letter_count = {} #För bokstav och sin frekvens!
    for letter in incorrect_letters:
        letter_count[letter] = letter_count.get(letter, 0) + 1 
    return letter_count

def compare_words(word_input, word_text):
    """Compares each letter of the user's input word with the correct word."""
    correct, incorrect = [], [] 
    for i, char in enumerate(word_text):
        if i < len(word_input) and word_input[i] == char:
            correct.append(char)
        else:
            incorrect.append(char)  
    return correct, incorrect

def compare_sentence(sentence, user_input):
    """Compares the user's input sentence with the correct sentence."""
    input_words = []
    for word in user_input.split():  
        if word:  
            input_words.append(word)
    
    correct_words = sentence.split()
    incorrect_words = []
    total_correct_letters = 0
    total_letters = 0

    for word in correct_words:
        total_letters += len(word)

    all_incorrect_letters = []
    correct_word_count = 0

    for i, word in enumerate(correct_words):
        if i < len(input_words):
            correct, incorrect = compare_words(input_words[i], word)
            total_correct_letters += len(correct)
            if not incorrect:
                correct_word_count += 1
            else:
                incorrect_words.append(word)
                all_incorrect_letters.extend(incorrect)
        else:
            incorrect_words.append(word)
            all_incorrect_letters.extend(word)

    word_accuracy = round((correct_word_count / len(correct_words)) * 100, 1)  
    letter_accuracy = round((total_correct_letters / total_letters) * 100, 1)
    
    return incorrect_words, word_accuracy, letter_accuracy, count_incorrect_letters(all_incorrect_letters)


def save_score(name, total_word_accuracy, difficulty):
    """ Appends the user's name, accuracy, and difficulty to 'score.txt' in the specified format. """
    with open("score.txt", "a", encoding='UTF-8') as file:
        file.write(f"{name}  {total_word_accuracy}  {difficulty}\n")

def compare_string(current_file, difficulty):
    """Runs the training session for the user with sentences from the file."""
    sentences = give_sentences(current_file)
    total_correct_words = 0
    total_correct_letters = 0
    total_letters = 0
    total_words = 0
    all_incorrect_letters = {}  

    start_time = time.time()
    for sentence in sentences:
        print(sentence)
        user_input = input("").strip()  
        incorrect_words, word_accuracy, letter_accuracy, incorrect_letter_count = compare_sentence(sentence, user_input)

        sentence_words = sentence.split()
        total_words += len(sentence_words)
        total_correct_words += (len(sentence_words) - len(incorrect_words))

        letter_count = len(sentence.replace(" ", "")) 
        total_correct_letters += letter_accuracy * letter_count / 100

        for word in sentence_words:
            total_letters += len(word)

        for letter, count in incorrect_letter_count.items(): 
            all_incorrect_letters[letter] = all_incorrect_letters.get(letter, 0) + count
            
        if incorrect_words:
            print("Misspelled words:", ' '.join(incorrect_words))
            print("Incorrect letters:")
            sorted_incorrect_letters = sorted(
                sorted(incorrect_letter_count.items(), key=itemgetter(0), reverse=True), 
                key=itemgetter(1), reverse=True 
            )
            for letter, count in sorted_incorrect_letters:
                print(f"   {letter}: {count}")

        # Visa noggrannhet efter varje mening
        print(f"Word accuracy for this sentence: {word_accuracy}%")
        print(f"Letter accuracy for this sentence: {letter_accuracy}%\n")

    end_time = time.time()  #Förklara 
    elapsed_time = round(end_time - start_time, 2)
    gross_wpm, net_wpm, accuracy = calculate_wpm(start_time, end_time, total_words, len(all_incorrect_letters))

    total_word_accuracy = round((total_correct_words / total_words) * 100, 1) if total_words > 0 else 0  
    total_letter_accuracy = round((total_correct_letters / total_letters) * 100, 1) if total_letters > 0 else 0
    category = get_animal_category(net_wpm)

    print(f"Total time taken: {elapsed_time} seconds")
    print("Summary for the entire file:")
    print(f"Total Word Accuracy: {total_word_accuracy}%")
    print(f"Total Letter Accuracy: {total_letter_accuracy}%")
    print(f"Gross WPM: {gross_wpm}")
    print(f"Net WPM: {net_wpm}")
    print(f"Accuracy: {accuracy}%")
    print(f"Category: {category}")

    print("\nAll Incorrect Letters during the session:")
    sorted_all_incorrect_letters = sorted(
        sorted(all_incorrect_letters.items(), key=itemgetter(0), reverse=True),  
        key=itemgetter(1), reverse=True  # Sorterar sedan efter frekvens i fallande ordning
    )
    for letter, count in sorted_all_incorrect_letters:
        print(f"   {letter}: {count}")

    name = input("Enter your name to save your result: ").strip() 
    save_score(name, total_word_accuracy, difficulty)

def calculate_wpm(start_time, end_time, total_words, incorrect_count):
    """Calculate Gross WPM, Net WPM and Accuracy based on the typing time and word counts."""
    elapsed_time = end_time - start_time
    minutes = elapsed_time / 60
    #print(total_words)
    gross_wpm = round(total_words / minutes) 
    net_wpm = round((total_words - incorrect_count) / minutes) #Round för att avrunda uppåt minuterna
    accuracy = round((net_wpm / gross_wpm) * 100) if gross_wpm > 0 else 0 

    return gross_wpm, net_wpm, accuracy

def get_animal_category(net_wpm):
    """Returns an animal category based on the Net WPM."""
    categories = [   
        (120, "Peregrine falcon"),
        (100, "Golden eagle"),
        (90, "White-throated needletail"),
        (80, "Spur-winged goose"),
        (70, "Swordfish"),
        (60, "Cheetah"),
        (50, "Ostrich"),
        (40, "Gazelle"),
        (30, "Human"),
        (15, "Manatee"),
        (5, "Snail"),
        (0, "Sloth")
    ]
    for threshold, animal in categories: 
        if net_wpm >= threshold:
            return animal
    return "Unknown"

def difficulty_key(entry): 
    """Return a tuple used to sort by difficulty and accuracy."""
    difficulty_order = {'hard': 1, 'medium': 2, 'easy': 3}
    return (difficulty_order[entry[2]], -entry[1])  

def show_highscores(): 
    """Reads and displays the sorted highscores from the 'score.txt' file."""
    with open("score.txt", "r", encoding='UTF-8') as file:
        scores = file.readlines()

    score_data = []
    for score in scores:
        parts = score.strip().split()
        if len(parts) == 3:
            name = parts[0]
            accuracy = float(parts[1])  # Omvandlar precision till decimaltal för korrekt sortering
            difficulty = parts[2]
            score_data.append((name, accuracy, difficulty))

    # Sorterar med ett enda anrop på `sort()` med hjälp av `difficulty_key`
    score_data.sort(key=difficulty_key)

    print("\nHighscores:")
    for entry in score_data:
        print(f"{entry[0]}  {entry[1]}  {entry[2]}")
