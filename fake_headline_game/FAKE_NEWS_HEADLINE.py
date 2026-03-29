# 1- import the random module
import random

# 2- create subjects
subjects = [
    "Susanta",
    "Sayan",
    "Ayan",
    "Saniya",
    "sayanika"
    ]
   
actions = [
    "dancing during freshers",
    "is cooking my head",
    "crying for gf",
    "create new project"
    ]
    
place_or_things = [
    "in the room",
    "under ground",
    "under pressure",
    "with joy",
    "at night"
    ]
    
# 3- start the headline generation loop
while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place_or_thing = random.choice(place_or_things)
    
    headline = f" BREAKING NEWS: {subject} {action} {place_or_thing} "
    print("\n" + headline)
    
    user_input = input("\nDo you want another headline? (yes/no): ").strip()
    if user_input == "no":
        break
        
#print goodbye message
print("\nThanks for using the Fake News Headline Generator. Have a fun day")
