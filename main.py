from dictionaries import hausa, yoruba, igbo, berom, tarok

LANGUAGES = {
    "1": ("Hausa", hausa),
    "2": ("Yoruba", yoruba),
    "3": ("Igbo", igbo),
    "4": ("Berom", berom),
    "5": ("Tarok", tarok),
}

print("=== Nigerian Languages Dictionary ===")
for number, (name, _) in LANGUAGES.items():
    print(f"{number}. {name}")

choice = input("\\nSelect a language (1-5): ").strip()

if choice not in LANGUAGES:
    print("Invalid choice. Please select a number from 1 to 5.")
else:
    language_name, selected_dictionary = LANGUAGES[choice]
    word = input(f"Enter an English word to translate into {language_name}: ").strip().lower()

    if word in selected_dictionary:
        translation = selected_dictionary[word]
        if translation.startswith("[NEEDS"):
            print(f"Translation for '{word}' has not yet been confirmed by a fluent {language_name} speaker.")
        else:
            print(f"{word.title()} in {language_name}: {translation}")
    else:
        print(f"'{word}' is not in the dictionary. Please try one of the 20 listed words.")
