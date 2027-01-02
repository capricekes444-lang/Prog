# names = ["Caprice", "Sally", "Suii",  "poo", "shoo"]


# for name in names:
#     print("Hello", name)

# Write a function named print_right that takes a string named text as a parameter and prints the string with enough leading spaces that the last letter of the string is in the 40th column of the display.

def print_right(text):
    print(len(text[:40]))
    
print_right('caprice')
