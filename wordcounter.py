def word_counter(filename):
    try:
        with open(filename,'r') as file:
            content=file.read()
            words=content.split()

            print(f"file:{filename}")
            print(f"Total Characters:{len(content)}")
            print(f"Total words: {len(words)}")
            print(f"Total lines: {content.count(chr(10))+1}")
            print(f"\nwords found are: {words}")

    except FileNotFoundError:
        print(f"Error:file'{filename}'not found!")
    except Exception as e:
        print(f"error:{e}")  

filename =input("enter the filename: ")
word_counter(filename)



