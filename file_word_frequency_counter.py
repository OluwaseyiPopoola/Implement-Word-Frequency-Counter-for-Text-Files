from collections import Counter

def main():
    file_path = input("Enter file_path(e.g. C:/Users/HomePC/Documents/file.txt")

    words = get_words(file_path)
    c = Counter(words)
    display_word_count(c)
 

def get_words(file_path: str):
    with open(file_path, "r") as f:
        text = f.read()
    words = text.split()
    return words

def display_word_count(c: Counter):
    count = 0
    for word in c:
        if count >= 10:
            break
        print(f"word: {word} ; frequency: {c[word]}")
        count += 0




        


if __name__ == "__main__":
    main()