text = input("Введіть рядок: ")

result = []
for ch in text:
    if (ch, text.count(ch)) not in result:
        result.append((ch, text.count(ch)))

print(result)