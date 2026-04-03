import os
import string

arr = list(string.ascii_lowercase)

def clean_text(text):
    text = text.lower().strip()

    for c in string.punctuation:
        text = text.replace(c, "")

    text = " ".join(text.split())
    return text


def normalize(text):
    return "".join(text.lower().split())


def find_gif(text):
    folder = "static/ISL_Gifs"
    text_norm = normalize(text)

    for file in os.listdir(folder):
        if file.endswith(".gif"):
            name = file[:-4]
            name_norm = normalize(name)

            if name_norm == text_norm:
                return f"static/ISL_Gifs/{file}"

    return None


def text_to_sign(text):
    text = clean_text(text)

    gif_path = find_gif(text)
    if gif_path:
        return gif_path

    for word in text.split():
        gif_path = find_gif(word)
        if gif_path:
            return gif_path

    letter_images = []

    for ch in text:
        if ch in arr:
            path = f"static/letters/{ch}.jpg"
            if os.path.exists(path):
                letter_images.append(path)

    return letter_images