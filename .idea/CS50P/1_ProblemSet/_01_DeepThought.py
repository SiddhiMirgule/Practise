#implement a program that prompts the user for the answer to the Great Question of Life,
# the Universe and Everything, outputting Yes if the user inputs 42 or (case-insensitively) forty-two or forty two.
# Otherwise output No.

while True:
    n = input("What is the Answer to the great Question of Life, The Universe , and Everything?").strip().lower()

    if n == "42" or n == "forty-two" or n == "forty two" :
        print("Yes")
    else:
        print("No")