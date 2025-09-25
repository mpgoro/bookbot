def count_words(text):
    list_of_words = []
    list_of_words = text.split()
    num_words = len(list_of_words) 
    return num_words

def count_characters(text):
    text_lowercase = text.lower()
    
    ch_dict = {}
    
    for ch in text_lowercase:
        if ch not in ch_dict:
            ch_dict[ch] = 1
        else:
            ch_dict[ch] += 1
    
    return ch_dict


def sort_on(item):
    return item["num"]

def sort_characters(list_characters):
    list_dictionaries = []
    for ch in list_characters:
        list_dictionaries.append({"char" : ch, "num": list_characters[ch]})
    
    list_dictionaries.sort(reverse=True, key=sort_on)

    return list_dictionaries
    
