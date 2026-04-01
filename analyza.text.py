TEXTS = [
'''Situated about 10 miles west of Kemmerer,
Fossil Butte is a ruggedly impressive
topographic feature that rises sharply
some 1000 feet above Twin Creek Valley
to an elevation of more than 7500 feet
above sea level. The butte is located just
north of US 30 and the Union Pacific Railroad,
which traverse the valley.''',
'''At the base of Fossil Butte are the bright
red, purple, yellow and gray beds of the Wasatch
Formation. Eroded portions of these horizontal
beds slope gradually upward from the valley floor
and steepen abruptly. Overlying them and extending
to the top of the butte are the much steeper
buff-to-white beds of the Green River Formation,
which are about 300 feet thick.''',
'''The monument contains 8198 acres and protects
a portion of the largest deposit of freshwater fish
fossils in the world. The richest fossil fish deposits
are found in multiple limestone layers, which lie some
100 feet below the top of the butte. The fossils
represent several varieties of perch, as well as
other freshwater genera and herring similar to those
in modern oceans. Other fish such as paddlefish,
garpike and stingray are also present.'''
]

USERS = {
    'bob': '123',
    'alice': '456'
}   

LINE = '-' * 40

def main():
    print (LINE)
    print ("Welcome to the app. Please log in:")
    print (LINE)
    username = input("USERNAME: ")
    password = input("PASSWORD: ")
    if username in USERS and USERS[username] == password:
        print (LINE)
        print ("We have 3 texts to be analyzed.")
        print (LINE)
        text_choice = input("Enter a number btw. 1 and 3 to select: ")
        if text_choice in ['1', '2', '3']:
            text = TEXTS[int(text_choice) - 1]
            words = text.split()
            word_count = len(words)
            titlecase_count = sum(1 for word in words if word.istitle())
            uppercase_count = sum(1 for word in words if word.isupper())
            lowercase_count = sum(1 for word in words if word.islower())
            numeric_count = sum(1 for word in words if word.isnumeric())
            numeric_sum = sum(int(word) for word in words if word.isnumeric())
            
            lengths = {}
            for word in words:
                l = len(word)
                lengths[l] = lengths.get(l, 0) + 1

            print (LINE)
            print (f"There are {word_count} words in the selected text.")
            print (f"There are {titlecase_count} titlecase words.")
            print (f"There are {uppercase_count} uppercase words.")
            print (f"There are {lowercase_count} lowercase words.")
            print (f"There are {numeric_count} numeric strings.")
            print (f"The sum of all numbers is {numeric_sum}.")
            print (LINE)
            print (f"LEN| OCCURRENCES |NR.")
            print (LINE)
            for length in sorted(lengths.keys()):
                count = lengths[length]
                print (f"{length}|{'*' * count:<13}|{count}")
        else:
            print ("Invalid selection, exiting.")
    else:
        print ("Invalid credentials, exiting.")

if __name__ == "__main__":
    main()