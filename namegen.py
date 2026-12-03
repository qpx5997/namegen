import random
CONSONANTS = ["b", "c", "d", "f", "g", "h", "j", "k", "l", "m", "n", "p", "q", "r", "s", "t", "v", "w", "x", "y", "z", "sh", "ch", "ph", "th"]
VOWELS = ["a", "e", "ee", "i", "o", "oo", "u", "y"]

def randname_customizable(template, capitalize=False):
    return_name = ""
    for letter in template:
        if letter == "c":
            return_name += random.choice(CONSONANTS)
        elif letter == "v":
            return_name += random.choice(VOWELS)
        else:
            raise SyntaxError(f"Undefined letter type: \"{letter}\". Did you mean \"c\" or \"v\"?")
    if capitalize == True:
        return_name = return_name[0].upper() + return_name[1:]  
    return return_name

def randname(length=None, capitalize=False):
    if length is None:
        length = random.randint(5, 8)
    template = ""
    for i in range(length):
        template += random.choice(["c", "v"])
    if capitalize == True:
        return_name = randname_customizable(template, capitalize=True)
    else:
        return_name = randname_customizable(template)
    return return_name
