import random
data = [
    {
        'name': 'Instagram',
        'follower_count': 346,
        'description': 'Social media platform',
        'country': 'United States'
    },
    {
        'name': 'Cristiano Ronaldo',
        'follower_count': 215,
        'description': 'Footballer',
        'country': 'Portugal'
    },
    {
        'name': 'Ariana Grande',
        'follower_count': 183,
        'description': 'Musician and actress',
        'country': 'United States'
    },
    {
        'name': 'Dwayne Johnson',
        'follower_count': 181,
        'description': 'Actor and professional wrestler',
        'country': 'United States'
    },
    {
        'name': 'Kylie Jenner',
        'follower_count': 174,
        'description': 'Media personality',
        'country': 'United States'
    },
    {
        'name': 'Lionel Messi',
        'follower_count': 160,
        'description': 'Footballer',
        'country': 'Argentina'
    },
    {
        'name': 'Selena Gomez',
        'follower_count': 151,
        'description': 'Musician and actress',
        'country': 'United States'
    },
    {
        'name': 'Kim Kardashian',
        'follower_count': 143,
        'description': 'Media personality',
        'country': 'United States'
    },
    {
        'name': 'Beyonce',
        'follower_count': 120,
        'description': 'Musician',
        'country': 'United States'
    },
    {
        'name': 'Neymar',
        'follower_count': 119,
        'description': 'Footballer',
        'country': 'Brazil'
    },
    {
        'name': 'Taylor Swift',
        'follower_count': 112,
        'description': 'Musician',
        'country': 'United States'
    },
    {
        'name': 'Virat Kohli',
        'follower_count': 270,
        'description': 'Cricketer',
        'country': 'India'
    },
    {
        'name': 'YouTube',
        'follower_count': 100,
        'description': 'Video sharing platform',
        'country': 'United States'
    },
    {
        'name': 'NASA',
        'follower_count': 96,
        'description': 'Space agency',
        'country': 'United States'
    },
    {
        'name': 'Nike',
        'follower_count': 90,
        'description': 'Sportswear brand',
        'country': 'United States'
    },
    {
        'name': 'Shakira',
        'follower_count': 91,
        'description': 'Musician',
        'country': 'Colombia'
    },
    {
        'name': 'FC Barcelona',
        'follower_count': 125,
        'description': 'Football club',
        'country': 'Spain'
    },
    {
        'name': 'Real Madrid',
        'follower_count': 170,
        'description': 'Football club',
        'country': 'Spain'
    },
    {
        'name': 'Billie Eilish',
        'follower_count': 110,
        'description': 'Musician',
        'country': 'United States'
    },
    {
        'name': 'Kylian Mbappe',
        'follower_count': 125,
        'description': 'Footballer',
        'country': 'France'
    }
]
def format(account):
    account_name = account['name']
    account_des = account['description']
    account_cot = account['country']
    return f"\n{account_name}\na {account_des}\nFrom {account_cot}"

def check_answer(user_guess , a_follwers , b_followers):
    if a_follwers > b_followers:
        return user_guess == "a"
    else:
        return user_guess == "b"

account_b = random.choice(data)
score = 0

to_countinue = True
while to_countinue:
    account_a = account_b
    account_b = random.choice(data)
    if account_a == account_b:
        account_b = random.choice(data)

    print(f"Compare A: {format(account_a)}")
    print(f"Against B: {format(account_b)}")
    guess = input("Who has more followers? Type A or B:\n").lower()

    a_follower_count = account_a["follower_count"]
    b_follower_count = account_b["follower_count"]
    is_correct = check_answer(guess , a_follower_count , b_follower_count)

    if is_correct:
        score += 1
        print(f"You'r Right , And your score is {score}")
    else:
        print(f"Sorry That's Worng , Final score is {score}")
        to_countinue = False
            
