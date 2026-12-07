from tkinter import Entry, Label, Tk, Button, StringVar


window = Tk()
window.title("igbo_language")
window.geometry("500x250")


entry = Entry(window)
entry.pack()


result = StringVar()
result_label = Label(window, textvariable=result)
result_label.pack()

igbo_language = {
    "hello": "Ndewo",
    "thank you": "Daalụ",
    "please": "Biko",
    "yes": "Ee",
    "no": "Mba",
    "water": "Mmiri",
    "food": "Nri",
    "head": "Isi",
    "house": "Ụlọ",
    "sibling": "Nwanne",
    "friend": "Enyi",
    "child": "Nwa",
    "sky": "Eluigwe",
    "world": "Ụwa",
    "sun": "Anyanwụ",
    "peace": "Udo",
    "mother": "Nne",
    "father": "Nna",
    "hand": "Aka",
    "love": "Ịhụnanya"
}


def search_word(word):
    word = word.lower().strip()

    if word in igbo_language:
        result.set(igbo_language[word])
    else:
        result.set("Sorry, word not available")



Button(
    window,
    text="translate",
    command=lambda: search_word(entry.get())
).pack()

window.mainloop()
