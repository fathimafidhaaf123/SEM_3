# 1. Print five * symbols vertically
for i in range(5):
    print("*")

print()  # Blank line

# 2. Print ten # symbols vertically
for i in range(10):
    print("#")

print()  # Blank line

# 3. Print a horizontal line of ten * symbols
print("*" * 10)

print()  # Blank line

# 4. Print a horizontal line of twenty = symbols
print("=" * 20)

print()  # Blank line

# 5. Print five 😊 emojis in one row
print("😊" * 5)

print()  # Blank line

# 6. Print the numbers from 1 to 10 on one line
for i in range(1, 11):
    print(i, end=" ")
# 1. Pattern
for i in range(1, 6):
    print("*" * i)

print()

# 2. Pattern
for i in range(1, 6):
    print("#" * i)

print()

# 3. Pattern
for i in range(1, 6):
    print("@" * i)

print()

# 4. Pattern
for i in range(1, 6):
    print("$" * i)

print()

# 5. Reverse Pattern
for i in range(5, 0, -1):
    print("*" * i)

print()

# 6. Number Pattern
for i in range(1, 6):
    print(str(i) * i)

print()

# 7. Alphabet Pattern
letters = "ABCDE"
for i in range(5):
    print(letters[i] * (i + 1))

print()

# 8. Emoji Pattern
for i in range(1, 6):
    print("😊" * i)

print()

# 9. Square
for i in range(5):
    print("*" * 5)

print()

# 10. Rectangle
for i in range(4):
    print("#" * 8)

print()

# 11. Number Pattern
for i in range(1, 6):
    print(str(i) * 5)

print()

# 12. Pattern
for i in range(5):
    print("12345")

print()

# 13. Pattern
for i in range(1, 6):
    for j in range(i, i + 5):
        print(j, end="")
    print()

print()

# 14. Hollow Square
for i in range(5):
    if i == 0 or i == 4:
        print("*" * 5)
    else:
        print("*   *")

print()

# 15. Hollow Rectangle
for i in range(4):
    if i == 0 or i == 3:
        print("#" * 8)
    else:
        print("#      #")

print()

# 16. Pyramid
for i in range(1, 6):
    print(" " * (5 - i) + "*" * (2 * i - 1))

print()

# 17. Inverted Pyramid
for i in range(5, 0, -1):
    print(" " * (5 - i) + "*" * (2 * i - 1))

print()

# 18. Diamond
for i in range(1, 6):
    print(" " * (5 - i) + "*" * (2 * i - 1))
for i in range(4, 0, -1):
    print(" " * (5 - i) + "*" * (2 * i - 1))

print()

# 19. Simple House
print("   *")
print("  * *")
print(" *****")
print(" *   *")
print(" *****")

print()

# 20. Christmas Tree
print("    *")
print("   ***")
print("  *****")
print(" *******")
print("*********")
print("   ***")
print("   ***")

print()

# 21. Heart Shape
print(" **   ** ")
print("**** ****")
print(" ********")
print("  ******")
print("   ****")
print("    **")

print()

# 22. First Letter of My Name (C)
print(" *****")
print("*")
print("*")
print("*")
print(" *****")

print()

# 23. Checkerboard Pattern
for i in range(5):
    if i % 2 == 0:
        print("XOXOXO")
    else:
        print("OXOXOX")

print()

# 24. Own Pattern
for i in range(1, 6):
    print("#" * i + "@" * (6 - i))