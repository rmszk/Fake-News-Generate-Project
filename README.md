# **All Project📝 Description Detials with Pseudocode**

## **📰 Fake News Generator 📌 Overview**

Fake News Generator is a simple Python project that creates random fake news headlines for practice and fun.
It uses three lists:

Subjects (Famous Pakistani celebrities, politicians, singers, TikTokers, etc.)

Actions (Funny or random activities)

Places (Popular locations in Pakistan)

By combining these lists, the program generates unique and humorous fake news sentences.

## **🛠️ Installation & Usage**
 1. Clone this repository:
     git clone https://github.com/rmszk/Fake-News-Generate-Project
     cd Fake-News-Generator

 2. Run the Python script:
     Python Fake_Headline_generater.py
    

## **🎯 Example Output**
Imran Khan secretly opened a tea shop in Karachi.  
Atif Aslam started dancing in Lahore.  
Ali Zafar launched a rocket from Islamabad.  

## **📂 Project Structure**
Fake-News-Generator/

│── Fake_Headline_generater.py      # Main script

│── README.md                       # Documentation

## **📌 Purpose**
This project is created for educational purposes only and should not be used to spread misinformation.
It’s just for fun and practice while learning Python. 🎉



 ## Concept                        What it Means in This Project
- 1. Lists                           : To store Groups of words like Name, Action, And Place
- 2. random.choice()                 : To pick one item randomly from a list
- 3. print()                         : To  show the fake headline on screen
- 4. input()                         : To ask the user if they want another headline
- 5. while loop                      : To repeat the Process until the user say "No"
- 6. string Concatenate or f-strings : To form sentence using selected words


## **Description of the project** 
! Step           Description
- step.1     :    Import the [random] module
- step.2     :    Create lists of [Subject,Action,Place] all with Pakistan example
- step.3     :    use [random.choice()] to pick one word from each list
- step.4     :    Combine the words into a Headline using formatting
- step.5     :    Print the headline to the user
- step.6     :    Ask the user if they want another headline
- step.7     :    If yes,repeat; if no,stop the program

## pseudocode of Fake Headline Generater code 

- 1. ✅Start the program💻

- 2. Import the 'random' Module

- 3. CREATE a list of Subjects (Pakistan ke mashhoor log)
subjects = [
    "Imran Khan", "Nawaz Sharif", "Bilawal Bhutto", 
    "Mahira Khan", "Humayun Saeed", "Mehwish Hayat", 
    "Atif Aslam", "Ali Zafar", "Abida Parveen", 
    "Ayeza Khan", "Fawad Khan", "Sajal Aly", 
    "Jannat Mirza", "Areeka Haq", "Zulqarnain Sikandar", 
    "Babar Azam", "Shaheen Afridi", "Shahid Afridi", 
    "Irfan Junejo", "Shahveer Jafry", "Ducky Bhai", 
    "Hamid Mir", "Kamran Khan", "Arshad Sharif", 
    "Malik Riaz", "Mian Mansha", "Shahid Khan", 
    "Malala Yousafzai", "Jibran Nasir", "Edhi Foundation"
]

- 4. CREATE a list of Actions (jo kaam fake news me dikhaye ja sakte hain)
actions = [
    "ne naya project announce kiya", 
    "ko jail se riha kar diya", 
    "ne election jeet liya", 
    "ke naye gaane ne record tod diya", 
    "ko award mila", 
    "ne charity start ki", 
    "ne social media per viral video banayi", 
    "ne cricket match jeet liya", 
    "ko controversy me phansa diya gaya", 
    "ne ek badi investment ki"
]

- 5. CREATE a list of Places (Pakistan ke mashhoor shehr/jagah)
places = [
    "Islamabad", 
    "Lahore", 
    "Karachi", 
    "Rawalpindi", 
    "Multan", 
    "Peshawar", 
    "Faisalabad", 
    "Quetta", 
    "Hyderabad", 
    "Murree"
]

- 6. START a loop (use while loop) that keeps running until the say "No"
   >A. RANDOMLY Choose one item form each list (Subject, Action, Place)
   >B. COMINE the three Choose words into one Sentence using string formatting 
    Example format : "BREAKING: {subject} {action} {place}!"
   >C. PRINT the final fake  news headline
   >D. ASK the user if they want to generate another headline (Yes/No)
   >E. IF user says "no",END the loop

- 7. PRINT a goodbye Message
- 8. END the program





## ♻ Feature Update my project Idea
1. News📰 Catogery option idea    :    🎥Movies Fake News, 🏏Sports Fake News, Politics Fake News,
2. user Suggested for Headline Download form text file, image picture 