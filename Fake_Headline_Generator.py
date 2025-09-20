# 1 --> Import the Random Module :
import random 

# 2 --> create Subjects 

subjects=[
    "Shahrukh Khan",
    "Virat Kohli",
    "Nirmala Sitharaman",
    "Prime Minister Modi",
    "A Mumbai Cat",
    "A group Of Monkeys",
    "Auto Rikshaw Driver From Delhi",
]

actions=[
    "Launches",
    "Cancels",
    "Dances with",
    "eats",
    "Declares Wars on ",
    "Celebrates",
]


places_or_things=[
    "at Red Fort",
    "in Mumbai local Train",
    "a plate of samosa ",
    "inside parliament",
    "at Ganga Ghat",
    "During Ipl Match",
    "at India Gate",
]

#3--> Start the Headline generation Loop
while True:
    subject=random.choice(subjects)
    action=random.choice(actions)
    place_or_thing=random.choice(places_or_things)
    Headline=f"BREAKING NEWS : {subject} {action} {place_or_thing}"
    print("\n" + Headline)
    save_input=input("Do youu want save this headline to txt file? (yes/no)").strip().lower()
    if  save_input=="yes":
        with open("Fake.txt","a",encoding="utf-8")as f:
            f.write(Headline +"\n")
            print("\n Great! Headline saved to Fake.txt!")
    user_input=input("\n Do you wnt another headline (yes/no) ? ").strip().lower()
    if user_input=="no":
        break
print("\n Thanks For using Fake Headline Generator! Have a Fun Day.")
