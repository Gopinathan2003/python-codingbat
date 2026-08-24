def parrot_trouble(talking, hour):
    if talking and ( hour > 6 or hour < 21):
        return True
    else:
        return False

def parrot_trouble(talking, hour):
  return (talking and (hour < 7 or hour > 20))



print(parrot_trouble(True, 6)) # if we are truble return True
print(parrot_trouble(True, 7)) # False
print(parrot_trouble(False, 21))