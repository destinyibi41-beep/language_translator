from tkinter import Entry, Label, Tk, Button, StringVar


window = Tk()
window.title("yoruba_language")
window.geometry("500x250")

entry = Entry(window)
entry.pack()


result = StringVar()
result_label = Label(window, textvariable=result)
result_label.pack()


yoruba_language = {
    "hello": "Bawo",
    "thank you": "E se",
    "please": "Jowo",
    "yes": "Beeni",
    "no": "Rara",
    "water": "Omi",
    "food": "Ounje",
    "head": "Ori",
    "house": "Ile",
    "sibling": "Omo iya",
    "friend": "Ore",
    "child": "Omo",
    "sky": "Orun",
    "world": "Aye",
    "sun": "Oorun",
    "peace": "Alafia",
    "mother": "Iya",
    "father": "Baba",
    "hand": "Owo",
    "love": "Ife"
}


def search_word(word):
    word = word.lower().strip()

    if word in yoruba_language:
        result.set(yoruba_language[word])
    else:
        result.set("Sorry, word not available")


Button(
    window,
    text="translate",
    command=lambda: search_word(entry.get())
).pack()


window.mainloop()
