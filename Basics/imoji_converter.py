massage  = input(">")
words = massage.split(' ')

emojis = {
    ":)" : "smile",
    ":(" : "sad"
}

output = ""

for word in words:
    output += emojis.get(word , word)+ " "

print(output)