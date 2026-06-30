# import random module to use random.randint
import random

# define a dictionary for 5 jokes
joke_dict = {
    0:"I'd tell you a joke about UDP, but you might not get it.",
    1:"I told my doctor that I broke my arm in two places, and he told me to stop going to those places.",
    2:"I used to play the piano by ear, but now I use my hands",
    3:"I have a few jokes about unemployed people, but none of them work.",
    4:"I used to think I was indecisive, but now I'm not too sure."
    }

# print a random joke from the dictionary 
print(f"Joke for the Day: {joke_dict[random.randint(0,len(joke_dict)-1)]}")