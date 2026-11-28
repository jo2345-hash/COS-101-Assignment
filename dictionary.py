print("Welcome to the Dictionary!")
print("You can look up the English meaning of words in other languages.")
print("Select a language to start:")
print("1. Yoruba")
print("2. Igbo")
print("3. Hausa")
print("4. Idoma")
print("5. Edo")

choice = input('Select a language to start(1-5): ')


     

yoruba_dictionary = {
    'wa': 'Come',
    'jẹ': 'Eat',
    'lọ': 'Go',
    'Ọwọ́': 'Hand',
    'Ẹsẹ̀': 'Leg',
    'Ilé': 'House',
    'ọrẹ': 'Friend',
    'ọjọ': 'Day',
    'ọjọ́gbọn': 'Wise',
    'Enu': 'Mouth',
    'Ọmọ': 'Child',
    'Ọ̀rọ̀': 'Word',
    'Aṣọ': 'Cloth',
    'Omi': 'Water',
    'Báwo ni?': 'How are you?',
    'Ẹ káàárọ̀': 'Good morning',
    'Ẹ káàsán': 'Good afternoon',
    'Ẹ káalẹ́': 'Good evening',
    'Ẹ káàbọ̀': 'Welcome',
    'Ẹ ṣé': 'Thank you',
}

idoma_dictionary = {
    'Come' : 'Wā'
    'Eat' : 'Lé'
    'Go' : 'Nyọ'
    'Hand' : 'Abọ'
    'Leg' : 'Ikpo'
    'House' : 'Ọlẹ/Inù'
    'Friend' : 'Ọkpa/Òyà'
    'Day' : 'Ẹnọ' 
    'Wise' : 'Jéeyī'
    'Mouth' : 'Okonu'
    'Child' : 'Ọyi'
    'Word' : 'Ẹla'
    'Cloth' : 'Ẹpa'
    'Water' : 'Enyi/Enkpo'
    'How are you' : 'À gbẹ̀ hìì?'
    'Good morning' : 'Nma ochi'
    'Good afternoon' : 'Nma ẹnọ'
    'Good evening' : 'Nma ọnẹ'
    'Welcome' : 'Ahinya owa'
    'Thank you' : 'Ahinya/Anya' 
}


igbo_dictionary = {
    "come" : "Bia",
    "Eat" : "Rie",
    "Go" : "Gaa",
    "Hand" : "Aka",
    "leg" : "Ükwụ",
    "House" : "Ụlọ",
    "Friend" : "Enyi",
    "Day"  : "Ụbọchị",
    "Wise"  : "Amamihe",
    "Mouth" : "Ọnụ",
    "Child" : "Nwa",
    "Word" : "Okwu",
    "Cloth" : "Uwe",
    "Water" : "Mmiri",
    "How are you" : "Kedu ka ị mere",
    "Good morning" : "Ụtụtụ ọma",
    "Good afternoon" : "Ehihie ọma",
    "Good evening" : "Mgbede ọma",
    "Welcome" : "Nnọọ",
    "Thank you" : "Daalụ",
}

word = input("Enter a  word to look up its English meaning: ")
if word in yoruba_dictionary:
    print(f"The English meaning of '{word}' is: {yoruba_dictionary[word]}")
else:
    print(f"Sorry, '{word}' not found in the dictionary.")

if choice == '1':
    print("You have selected Yoruba.")
    print(f"Yoruba Dictionary: {yoruba_dictionary}")

elif choice == '2':
    print('You have selected Igbo.')
    print(f'Igbo Dictionary: {igbo_dictionary}')

elif choice == '3':
    print('You have selected Hausa.')
    print(f'Hausa Dictionary: {hausa_dictionary}')

elif choice == '4':
    print('You have selected Idoma.')
    print(f'Idoma Dictionary: {idoma_dictionary}')

elif choice == '5':
    print('You have selected Edo.')
    print(f'Edo Dictionary: {edo_dictionary}')
