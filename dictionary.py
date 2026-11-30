print("=" * 45)
print("NIGERIAN LANGUAGES DICTIONARY")
print("=" * 45)
print("Translate words between English and Nigerian languages.")
#1. YORUBA DICTIONARY 
yoruba_dictionary = {
    "Come": "wa",
    "Eat": "jẹ",
    "Go": "lọ",
    "Hand":"Ọwọ́",
    "Leg": "Ẹsẹ̀",
    "House": "Ilé",
    "Friend": "ọrẹ",
    "Day ": "ọjọ́",
    "Wise": "ọjọ́ gbọn",
    "Mouth": "Ẹnu",
    "Child": "Ọmọ",
    "Word": "Ọ̀rọ̀",
    "Cloth": "Aṣọ",
    "Water": "Omi",
    "How are you?": "Báwo ni?",
    "Good morning": "Ẹ káàárọ̀",
    "Good afternoon": "Ẹ káàsán",
    "Good evening": "Ẹ káalẹ́",
    "Welcome": "Ẹ káàbọ̀",
    "Thank you": "Ẹ ṣé"
}



#2. IGBO DICTIONARY
igbo_dictionary = {
    "come": "Bịa",
    "eat": "Rie",
    "go": "Gaa",
    "hand": "Aka",
    "leg": "Ụkwụ",
    "house": "Ụlọ",
    "friend": "Enyi",
    "day": "Ụbọchị",
    "wise": "Amamihe",
    "mouth": "Ọnụ",
    "child": "Nwa",
    "word": "Okwu",
    "cloth": "Uwe",
    "water": "Mmiri",
    "how are you?": "Kedu ka ị mere?",
    "good morning": "Ụtụtụ ọma",
    "good afternoon": "Ehihie ọma",
    "good evening": "Mgbede ọma",
    "welcome": "Nnọọ",
    "thank you": "Daalụ"
}


#3. HAUSA DICTIONARY
hausa_dictionary = {
    "come": "Zo",
    "eat": "Ci",
    "go": "Tafi",
    "hand": "Hannu",
    "leg": "Kafa",
    "house": "Gida",
    "friend": "Aboki",
    "day": "Rana",
    "wise": "Mai hikima",
    "mouth": "Baki",
    "child": "Yaro",
    "word": "Kalma",
    "cloth": "Tufafi",
    "water": "Ruwa",
    "how are you?": "Yaya kake?",
    "good morning": "Ina kwana",
    "good afternoon": "Barka da rana",
    "good evening": "Barka da yamma",
    "welcome": "Sannu da zuwa",
    "thank you": "Na gode"
}


#4. IDOMA DICTIONARY 
idoma_dictionary = {
    "come": "Wā",
    "eat": "Lé",
    "go": "Nyọ",
    "hand": "Abọ",
    "leg": "Ikpo",
    "house": "Ọlẹ/Inù",
    "friend": "Ọkpa/Òyà",
    "day": "Ẹnọ",
    "wise": "Jéeyī",
    "mouth": "Okonu",
    "child": "Ọyi",
    "word": "Ẹla",
    "cloth": "Ẹpa",
    "water": "Enyi/Enkpo",
    "how are you?": "À gbẹ̀ hìì?",
    "good morning": "Nma ochi",
    "good afternoon": "Nma ẹnọ",
    "good evening": "Nma ọnẹ",
    "welcome": "Ahinya owa",
    "thank you": "Ahinya/Anya"
}


#5. EDO DICTIONARY 
edo_dictionary = {
    "come": "Wá",
    "eat": "Ríẹ̀",
    "go": "Lọ",
    "hand": "Ọ́ wọ́ ",
    "leg": "Ẹ̀sẹ̀",
    "house": "Ụ̀lọ",
    "friend": "Ọ̀rẹ́ ",
    "day": "Ẹ̀nẹ̀",
    "wise": "Ọ̀gbọ́ n",
    "mouth": "Ọ̀nọ̀",
    "child": "Ọmọ",
    "word": "Ẹ̀rọ̀",
    "cloth": "Ẹ̀kpà",
    "water": "Amẹn",
    "how are you?": "Kóyo?",
    "good morning": "Ọ̀bọ̀khìàn",
    "good afternoon": "Ọ̀bọ̀khìàn",
    "good evening": "Ọ̀bọ̀khìàn",
    "welcome": "Kóyo",
    "thank you": "Ọ̀sẹ̀"
}


#LANGUAGE SELECTION
languages = {
"1": ("Yoruba", yoruba_dictionary),
"2": ("Igbo", igbo_dictionary),
"3": ("Hausa", hausa_dictionary),
"4": ("Idoma", idoma_dictionary),
"5": ("Edo", edo_dictionary)
}
while True:
    print("SELECT A LANGUAGE")
    print("1. Yoruba")
    print("2. Igbo")
    print("3. Hausa")
    print("4. Idoma")
    print("5. Edo")
    print("6. Exit")

    choice = input("\nSelect a language (1-6): ").strip()
  

    if choice not in languages:
        print("\nInvalid selection! Please select a number from 1 to 6.")
        print("\n" + "-" * 45)
        continue

    language, dictionary = languages[choice]
    print(f"\nYou have selected {language}.")

    if choice == "1":
        word = input("Enter a Yoruba word to find its English meaning: ").strip()

        # Case-insensitive Yoruba lookup, ignoring surrounding spaces in keys.
        result = next(
            (
                meaning
                for key, meaning in dictionary.items()
                if key.strip().casefold() == word.casefold()
            ),
            None
        )

        if result is not None:
            print(f"\nThe English meaning of '{word}' is: {result}")
        else:
            print(f"\nSorry, '{word}' was not found.")
    else:
        word = input("Enter an English word to translate: ").strip().casefold()
        result = next(
            (
                translation
                for english_word, translation in dictionary.items()
                if english_word.casefold() == word
            ),
            None
        )

        if result is not None:
            print(f"\nThe {language} translation of '{word}' is: {result}")
        else:
            print(f"\nSorry, '{word}' was not found.")

    print("\n" + "-" * 45)
