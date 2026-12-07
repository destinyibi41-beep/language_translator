from tkinter import Entry, Label, Tk, Button, StringVar


window = Tk()
window.title("tarok_language")
window.geometry("500x250")


entry = Entry(window)
entry.pack()


result = StringVar()
result_label = Label(window, textvariable=result)
result_label.pack()


tarok_language = {
    "water": "Ǹdàng",
    "mother": "Ùnaŋ",
    "father": "Ùpò",
    "child": "Ùyèn",
    "yes": "À",
    "no": "Oʼoʼ",
    "food": "Ǹrì",
    "house": "Ǹzhí"
}


def search_word(word):
    word = word.lower().strip()

    if word in tarok_language:
        result.set(tarok_language[word])
    else:
        result.set("Sorry, word not available")


Button(
    window,
    text="translate",
    command=lambda: search_word(entry.get())
).pack()

window.mainloop()
