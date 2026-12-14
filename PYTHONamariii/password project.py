import random
import string

colors ['yellow','red','blue','pink,' ,'grey','black','white']
shapes ['Ellipse','Diammond', 'Triangle' , 'Square' , 'Hexagon' , 'Rectangle' , 'oval']

print('welcome to password generator!')

while True:
      colors  = random.choice(colors)
      shapes = random.choice(shapes)
      number = random.randrange(0,100)
      special_char = random.choice(string.punctuation)

      password = color + shape + str(nummber) + special_char
      print('Your new password is %s' % password)

      response = input('Would you like another password? Type y or n; ')

      if reponse == 'n':
         break
      
