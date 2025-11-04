def get_num_words(text):
    word_list = text.split()
    return len(word_list)


def get_char_count(text):
    char_freq = {}
    for char in text:
        char = char.lower()
        if char in char_freq:
            char_freq[char] += 1
        else:
            char_freq[char] = 1
    return char_freq


def sort_on(char_dict):
    return char_dict["num"]


def get_sorted_list(char_dict):
    char_list = []
    for elem in char_dict:
        report_object = {"char": elem, "num": char_dict[elem]}
        char_list.append(report_object)
    char_list.sort(reverse=True, key=sort_on)
    return char_list
