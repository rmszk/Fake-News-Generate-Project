import random

# Create a list of Subjects (Pakistan ke mashhoor log)
subject = [
    "Imran Khan", "Nawaz Sharif", "Bilawal Bhutto",
    "Mahira Khan", "Humayun Saeed", "Mehwish Hayat",
    "Atif Aslam", "Ali Zafar", "Abida Parveen",
    "Ayeza Khan", "Fawad Khan", "Sajal Aly",
    "Jannat Mirza", "Areeka Haq", "Zulqarnain Sikandar",
    "Babar Azam", "Shaheen Afridi", "Shahid Afridi",
    "Irfan Junejo", "Shahveer Jafry", "Ducky Bhai",
    "Nida Yasir", "Wasim Akram", "Shoaib Akhtar",
    "Ali Gul Pir", "Chai Wala", "Elon Musk",
    "Donald Trump", "Cristiano Ronaldo", "Lionel Messi",
    "Pathan Rickshaw Wala", "Burger Bacha", "Maths Teacher"
]

# Create a list of Actions (jo kaam fake news me dikhaye ja sakte hain)
actions = [
    "ne naya dance challenge start kar diya",
    "ne biryani ka hotel khol liya",
    "ko chhup kar TikTok banate pakra gaya",
    "ne azaadi march ke bajaye BBQ party kar li",
    "ke naye gaane par totay bhi nachne lage",
    "ko class teacher ne daant di",
    "ne cricket stadium main selfie session karwa liya",
    "ne beauty cream ka naya ad kar diya",
    "ko shopping mall main fans ne gher liya",
    "ne lassi ki factory lagayi",
    "ko free samosay mil gaye",
    "ne comedy show main dhol bajana shuru kar diya",
    "ne pizza par tax lagane ka mashwara diya",
    "ke hairstyle ne social media par tufaan macha diya",
    "ko match dekhte waqt chai gir gayi",
    "ne metro bus main song record kar liya",
    "ko sleepwalking karte hue dekh liya gaya",
    "ne shaadi main dance floor tod diya"
]

# Create a list of Places (Pakistan ke mashhoor shehr/jagah)
places = [
    "Islamabad main", "Lahore main", "Karachi main",
    "Murree ki mall road par", "Androon Lahore main", "Quetta ki chai hotel par",
    "Rawalpindi main", "Faisalabad ke bazar main", "Peshawar ke charsi tikka hotel par",
    "Dubai ke mall main", "London ki tube main", "New York ke street food stall par",
    "TikTok HQ main", "YouTube Studio main", "Netflix ke set par",
    "Shaadi hall main", "School ki canteen main", "Stadium ke beech main",
    "Rickshaw ke andar", "Donkey cart ke upar", "Village mela main"
]

# 3 Start  the headline generation Loop
while True:
    # Random Method call 
        list_subject = random.choice(subject)
        list_action = random.choice(actions)
        list_place = random.choice(places)

        # Concatenation Method for use perpose sentence join
        combine_headline = f"BREAKING NEWS: {list_subject} {list_action} {list_place}"
        print("\n" + combine_headline)

    
        user_input = input("\nAur headline dekhni hai kya? (bolo 'yes' ya 'no') 😜:").strip().lower()
        if user_input == "no":
                break
        
# End Program
print("\n Oye shukriyaa Fake News Headline Generator use karne ka😂 Ab chill maro, maze karo aur din ko full on mast bana do! 🚀😜")
print("\n")