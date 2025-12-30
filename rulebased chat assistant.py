# for the chatbot to wish according to time
import datetime
import time

name=input("Enter your name: ")

#datetime module mein datetime.now function hota hai
presentHour= datetime.datetime.now().hour

if 5<=presentHour<=11:
   print("good morning ", name)
elif 11<= presentHour<= 17:
   print ("good after noon",name)
elif 17<= presentHour<=23 :
   print("good evening ", name)  
else:
   print("good night",name)




print("Namaste!  welcome to your Personal chatbot.")
print("you can ask me basic questions, Type bye to exit the chat.")

#chatbot memory {dictionary of responses}
responses = {
    "hello": "Hi Welcome! How are you doing?",
    "hi" : "Hi Welcome! How are you doing?" , 
    "hey":"Hi Welcome! How are you doing?",
    "hii":"Hi Welcome! How are you doing?",
    "hello there":"Hi Welcome! How are you doing?",

    "how are you?":"I am good , what about you?, what's going on?",
    "how are you?":"I am good , what about you?, what's going on?",

    "who are you":" i am a smart chatbot, here to talk to you",
    "motivate me": "Every bug of your project makes you a better developer"
    
}

#Method/Function to get response of chatbot
#keyword[def] function(parameter):
    # logic

def getResponseOfBot(userQuestion):
    userQuestion= userQuestion.lower()
    for eachKey in responses:
        if eachKey in userQuestion:
            return responses[eachKey] #iterate each key
    
    return "To build a smart chatbot in Python without hardcoding every response, you need to move beyond simple rule-based systems and leverage Natural Language Processing (NLP) and machine learning (ML). "    


#take user input

while True:
    userInput=input("start your chat:")
    reply= getResponseOfBot(userInput)
    print("Bot response: ",reply)

    if "bye" in userInput.lower():
     break