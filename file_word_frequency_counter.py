from collections import Counter

def main():
    file_path = input("Enter file_path(e.g. C:/Users/HomePC/Documents/file.txt")

    words = get_words(file_path)
    c = Counter(words)
 

def get_words(file_path: str):
    with open(file_path, "r") as f:
        text = f.read()
    words = text.split()
    return words



        


if __name__ == "__main__":
    main()