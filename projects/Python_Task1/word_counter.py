try:
    file = open("sample.txt", "r")

    content = file.read()

    words = content.split()

    word_count = len(words)

    print("===== Word Counter =====")
    print("Total Words:", word_count)

    file.close()

except FileNotFoundError:
    print("Error: File not found!")