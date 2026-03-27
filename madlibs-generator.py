with open("story.txt", 'r') as f:
    story = f.read()

start_char = '['
end_char = ']'

words = set()
start_idx = -1

for i, char in enumerate(story):
    if char == start_char:
        start_idx = i
    if char == end_char and start_idx != -1:
        word = story[start_idx: i + 1]
        words.add(word)
        start_idx = -1

for word in words:
    answer = input(f"Please enter a word for {word}: ")
    story = story.replace(word, answer)

print(story)
