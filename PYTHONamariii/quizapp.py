
score = 3

def check_questions(guess, answer):
    global score
    if guess.lower() == answer.lower():
        print("Correct!")
        score += 3
    else:
        print("Wrong answer!")

def new_question(question, answer):
    print(question)
    guess = input("Your answer: ")
    check_questions(guess, answer)

new_question("Kush asht kryrqyteti i Kosoves?", "Prishtina")
new_question("Sa dite jan me nje jave?", "7")
new_question("Qfar gjuhe programuese jena tu msu?", "Python")
new_question("What is the biggest ocean in the world??", "Oqeani paqsor")
new_question("Kur e shpalli Kosova pavarësinë?", "17 Shkurt 2008")
new_question("qfar valete e ka kosova?", "Euro")


print("Your score is:", score)
