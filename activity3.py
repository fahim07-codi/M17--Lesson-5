print("🎉 Welcome to the Even & Odd Checker Game 🎉")

name = input("Enter your name: ")
n = int(input("Hi " + name + "! Enter a number: "))

if n % 2 == 0:
    print("✅", n, "is an EVEN number! Great choice 👍")
else:
    print("🔵", n, "is an ODD number! Nice pick 😄")

print("👏 Thanks for playing,", name + "!")
