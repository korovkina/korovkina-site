# ===== 1
title = "Programming"
print(title[0])
print(title[-1])
print(f"В строке {len(title)} символов")
# ===== 2
text = "developer"
print(text[2])
print(text[-2])
# ===== 3
word = "encyclopedia"
size = 4
start = (len(word) - size) // 2
print(word[start:start + size])
# ===== 4
long_word = "programming"
short_word = "turtle"
print(long_word[2:10])
print(short_word[2:10])
# ===== 5
name = "Alexander"
print(name[::-1])
print(name[:5][::-1])
# ===== 6
code = "A3C8D"
print(code[:1] + "0" + code[2:3] + "0" + code[4:])
# ===== 7
phrase = "pYtHon is fUN!"
print(phrase.upper())
print(phrase.lower())
print(phrase.title())
# ===== 8
sentence = "Apples are amazing and aromatic"
print(sentence.lower().count("a"))
# ===== 9
filename = "holiday_photo.JPG"
if filename.startswith("holiday") and filename.lower().endswith(".jpg"):
    print("Фотография из отпуска")
else:
    print("Другое изображение")
# ===== 10
dish = "  pasta carbonara "
print(f"Твоё любимое блюдо — {dish.strip().upper()}!")
# ===== 11
text = "Room 404, floor 3B"
letters = 0
digits = 0
for ch in text:
    if ch.isalpha():
        letters += 1
    elif ch.isdigit():
        digits += 1
print("Букв:", letters)
print("Цифр:", digits)
# ===== 12
s = "   Hello   world   "
print("[" + " ".join(s.split()) + "]")
# ===== 13
word1 = "level"
word2 = "python"
print(word1 == word1[::-1])
print(word2 == word2[::-1])
# ===== 14
sentence = "Python is   easy to  learn"
print(len(sentence.split()))
# ===== 15
text = "I like Java, Java is cool"
print(text.replace("Java", "Python"))
# ===== 16
name = "аННА"
animal = "КОТОВ"
print(f"{name.capitalize()} любит {animal.lower()}.")
# ===== 17
url1 = "https://example.com"
url2 = "http://example.com"
for url in [url1, url2]:
    if url.startswith("https://"):
        print("Безопасный протокол")
    else:
        print("Небезопасный протокол")
# ===== 18
text = "Алла ела арбуз, а Анна — апельсин"
print(text.lower().count("а"))
# ===== 19
text = "apple,banana,kiwi"
print(text.split(","))
# ===== 20
words = ["Python", "is", "awesome"]
print(" ".join(words))
# ===== 21
text = "Hello, World"
counts = {}
for ch in text.lower():
    if ch.isalpha():
        counts[ch] = counts.get(ch, 0) + 1
print(counts)
# ===== 22
sentence = "Python makes programming fun and simple"
longest = max(sentence.split(), key=len)
print(longest, len(longest))
# ===== 23
import string

text = "Hello, world! How's it going?"
print("".join(ch for ch in text if ch not in string.punctuation))
# ===== 24
sentence = "Python is a powerful and popular language"
n = 5
long_words = []
for w in sentence.split():
    if len(w) > n:
        long_words.append(w)
print(", ".join(long_words))
# ===== 25
text = "the quick brown fox"
parts = []
for w in text.split():
    parts.append(w.capitalize())
print("".join(parts))
