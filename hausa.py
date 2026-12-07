from tkinter import Entry, Label, Tk, Button, StringVar


window = Tk()
window.title("hausa_language")
window.geometry("500x250")


entry = Entry(window)
entry.pack()


result = StringVar()
result_label = Label(window, textvariable=result)
result_label.pack()


hausa_language = {
    "hello": "Sannu",
    "thank you": "Na gode",
    "please": "Don Allah",
    "yes": "Eh",
    "no": "A'a",
    "water": "Ruwa",
    "food": "Abinci",
    "head": "Kai",
    "house": "Gida",
    "sibling": "Dan uwa",
    "friend": "Aboki",
    "child": "Yaro",
    "sky": "Sama",
    "world": "Duniya",
    "sun": "Rana",
    "peace": "Zaman lafiya",
    "mother": "Uwa",
    "father": "Uba",
    "hand": "Hannu",
    "love": "Soyayya"
}


def search_word(word):
    word = word.lower().strip()

    if word in hausa_language:
        result.set(hausa_language[word])
    else:
        result.set("Sorry, word not available")



Button(
    window,
    text="translate",
    command=lambda: search_word(entry.get())
).pack()

window.mainloop()
