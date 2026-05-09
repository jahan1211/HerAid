with open('lib/main.dart', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# User confirmed Old FieldWorkerScreen is at lines 1140 to 1328
del lines[1139:1328]

with open('lib/main.dart', 'w', encoding='utf-8') as f:
    f.writelines(lines)
print("Deleted lines 1140-1328 to fix collision constraint.")
