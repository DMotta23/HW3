# Diogo Terra Simões da Motta

# =========================
# Functions
# =========================

def count_unique_words(filename):
    """
    Counts word frequencies in a text file.
    :param filename: path to txt file
    :return: dictionary {word: frequency}
    """
    word_dict = {}
    special_chars = ".,';?!:-_()[]{}\"\n\t" # removes quotes, line break, and tab

    with open(filename, encoding="utf-8") as f:
        for line in f:
            line = line.lower() # making everything lowercase

            # remove special characters
            for c in special_chars:
                line = line.replace(c, "")

            words = line.split(" ") # splitting words into list elements

            for word in words:
                if len(word) == 0:
                    continue

                if word not in word_dict:
                    word_dict[word] = 1 # adding unexisting word to word_dict
                else:
                    word_dict[word] = word_dict[word] + 1 # incrementing counter by 1

    return word_dict


def get_most_frequent_words(word_dict):
    """
    Returns the 10 most common words.
    :param word_dict: dictionary of word frequencies
    :return: list of strings with top 10 words
    """
    common_words = []

    frequencies = list(word_dict.values()) # making a list with frequencies
    frequencies.sort(reverse=True) # sorts in descending order
    frequencies = frequencies[:10] # gets 10 first words

    for freq in frequencies:
        for key, value in word_dict.items():
            if freq == value: # matching freq to value, so that word (key) can be retrieved
                entry = f"{key}: {value}"
                if entry not in common_words:
                    common_words.append(entry) # since many words can have the same frequency.

        if len(common_words) >= 10: # stops when list contains >= 10 words
            break

    return common_words


# =========================
# Main Program
# =========================

book1 = "the_iliad.txt"
book2 = "the_odyssey.txt"

# process books
dict1 = count_unique_words(book1)
dict2 = count_unique_words(book2)

unique1 = len(dict1)
unique2 = len(dict2)

print("\nUnique Words:")
print(f"Iliad unique words: {unique1}")
print(f"Odyssey unique words: {unique2}")

if unique1 > unique2:
    print("So, the Iliad uses more unique words.")
elif unique2 > unique1:
    print("So, the Odyssey uses more unique words.")
else:
    print("So, both books use the same number of unique words.")

print("\nTop Words:")
print("Iliad:")
for i, w in enumerate(get_most_frequent_words(dict1)):
    print(i+1,w)

print("\nOdyssey:")
for i, w in enumerate(get_most_frequent_words(dict2)):
    print(i+1,w)