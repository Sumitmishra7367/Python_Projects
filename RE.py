import random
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

while True:
    subject=random.choice(subjects)
    action=random.choice(actions)
    place_or_thing=random.choice(places_or_things)

    Headline =f"BREAKING NEWS : {subject} {action} {place_or_thing} "
    print("\n " + Headline)
    
    save_input=input("Do you want save this headline to file ? (yes/no) : ").strip().lower()
    if save_input=="yes":
        with open("Fake_News.txt","a",encoding="utf-8")as f:
            f.write(Headline + "\n")
            print("\n Great! Headline Saved to Fake_news.txt")

    user_input=input("\n Do you want another headline (yes/no) : ").strip().lower()
    if user_input=="no":
        break
print("\n Thanks for using Fake Headline Generator ! Have a fun day. ")

