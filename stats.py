def count_num_words(book: str):
    return len(book.split())

def get_char_counts(book: str) -> dict[str, int]:
    map = {}

    for char in book:
        curr = map.get(char.lower(), 0)
        map[char.lower()] = curr + 1

    return map

def sort_char_counts(char_dict: dict[str, int]):
    entries = list(char_dict.items())
    entries.sort(reverse=True, key=(lambda x: x[1]))

    sorted_dict = [{"char": str(ch), "num": int(num)} for ch, num in entries]

    return sorted_dict
