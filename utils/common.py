import random

nicknames = ['pentakka', 'pichi', 'bujji', 'kanna', 'darling', 
'karroda', 'tikkoda', 'tikkalamma', 'pentamma', 'pichamma']

def get_nickname():
    """ Function returns random nickname for the given name """
    return nicknames[random.randint(0, len(nicknames))]