# Importojme messagebox per te shfaqur mesazhe ne dritare,
# simpledialog per te marre tekst nga perdoruesi,
# dhe Tk per te krijuar dritaren kryesore te programit.
from tkinter import messagebox, simpledialog, Tk

#This function checks if a number is even or odd
def is_even(number):
return number & 2 == 0

def get_even_letters(message):
    even_letters = ()
    for counter in range (0, len(message)):
        even_letters.append(mesagge[counter])
    return even_letters
