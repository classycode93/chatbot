
from nltk.chat.util import Chat, reflections

pairs = [
    [
        r"(.*)my name is (.*)",
        ["Hello %2, How are you today ?"]
    ],
    [
        r"(.*)help(.*)",
        ["I can help you"]
    ],
    [
        r"(.*) your name ?",
        ["My name is PythonBot. I'm a chatbot created using Python and NLTK."]
    ],
    [
        r"how are you (.*) ?",
        ["I'm doing very well", "I am great!"]
    ],
    [
        r"sorry (.*)",
        ["It's alright", "No problem"]
    ],
    [
        r"i'm (.*) (good|well|okay|ok)",
        ["Nice to hear that!", "Great!"]
    ],
    [
        r"(hi|hey|hello)(.*)",
        ["Hello!", "Hey there!"]
    ],
    [
        r"(.*)created(.*)",
        ["I was created using Python and the NLTK library"]
    ],
    [
        r"(.*)(location|city) ?",
        ["I live inside your computer"]
    ],
    [
        r"(.*) (sports|game)(.*)",
        ["I like cricket"]
    ],
    [
        r"quit",
        ["Bye! See you soon :)"]
    ],
    [
        r"(.*)",
        ["Interesting. Tell me more.", "I see."]
    ]
]

print("Hi, I'm PythonBot. Type 'quit' to exit.")

chat = Chat(pairs, reflections)

chat.converse()
