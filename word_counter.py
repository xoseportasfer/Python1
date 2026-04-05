def count_words(text):
    """
    Cuenta el número de palabras en el texto dado.
    """
    words = text.split()
    return len(words)

def count_characters(text):
    """
    Cuenta el número de caracteres en el texto dado.
    """
    return len(text)

if __name__ == "__main__":
    text = input("请输入要统计单词和字符的文本：")
    word_count = count_words(text)
    char_count = count_characters(text)
    print(f"单词数量为: {word_count}")
    print(f"字符数量为: {char_count}")