weight = int(input("weight: "))
unit = input("(L)bs or (K)g: ")
if unit.upper() == "L":
    converted = weight * 0.45
    print(f"you are {converted} kiles")
else:
    converted = weight / 0.45
    print(f"you are {converted} pounds")
#Making a while loop:
i = 1
while i <= 5:
    print("*" * i)
    i = i + 1
print("C'est Fini!")
#Making a guessing game:
secret_number = 5
guess_count = 0
guess_limit = 3
while guess_count < guess_limit:
  guess = int(input("Guess: "))
  guess_count += 1
  if guess == secret_number:
      print("Tu as gagné!")
      break
else:
    print("Tu as perdu!")