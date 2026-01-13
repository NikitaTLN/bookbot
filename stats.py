def get_book_text(book_path):
    with open(book_path) as f:
        file_contents = f.read()
        return file_contents


def count_words(book_path):
    text = get_book_text(book_path)
    words = text.split()
    num_words = len(words)
    return num_words


def count_characters(book_path):
    text = get_book_text(book_path)
    text = text.lower()
    counts = {}
    for i in text:
        if i in counts:
            counts[i] = counts[i] + 1
        else:
            counts[i] = 1
    return counts

def sort_on(item):
    return item["num"]
    

def sort(book_path):
    counts = count_characters(book_path)
    result = []
    for i, count in counts.items():
        entry = {"char": i, "num": count}
        result.append(entry)
    result.sort(reverse=True, key=sort_on)
    return result
