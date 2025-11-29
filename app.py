import eel
import os
import subprocess
from datetime import datetime
import re
import sys


EDGE_PATH = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"


eel.init('web')



def open_edge_url(url):
    """Instantly open a URL in Microsoft Edge."""
    try:
        subprocess.Popen([EDGE_PATH, url])
    except Exception as e:
        print(f"Error opening Edge: {e}")
        return "Unable to open Microsoft Edge. Please check the path."

def search_google(query):
    """Formats a Google search URL and opens it."""
    open_edge_url(f"https://www.google.com/search?q={query}")

def calculate(expression):
    expression = expression.lower()
    expression = expression.replace("plus", " + ").replace("minus", " - ")
    expression = expression.replace("multiplied by", " * ").replace("divided by", " / ")
    expression = expression.replace("x", " * ")
    expression = re.sub(r'[^0-9+\-*/(). ]', '', expression).strip()

    if not expression:
        return "Sorry, I couldn't understand the calculation."
    try:
        
        result = eval(expression, {"__builtins__": None}, {})
        return f"The result is {result}"
    except Exception:
        return "Sorry, I couldn't calculate that."


@eel.expose 
def process_command(command):
    """Processes the command from JS and returns a string to be spoken."""
    command = command.strip()
    response_text = "I am not sure how to help with that." 

    if 'open camera' in command:
        os.system("start microsoft.windows.camera:")
        response_text = "Opening camera."
    elif 'open google' in command:
        open_edge_url("https://www.google.com")
        response_text = "Opening Google."
    elif 'open youtube' in command:
        open_edge_url("https://www.youtube.com")
        response_text = "Opening YouTube."
    elif 'open vs code' in command:
        try:
            os.startfile("D:\\Codes") 
            response_text = "Opening Visual Studio Code."
        except Exception:
            response_text = "Sorry, I couldn't find your VS Code directory."
    elif 'play music' in command:
        try:
            os.startfile("D:\\Music") 
            response_text = "Playing music."
        except Exception:
            response_text = "Sorry, I couldn't find your music directory."
    elif 'tell me a joke' in command:
        response_text = "AKTU is the best college in the whole universe."
    elif 'what is the time' in command:
        now = datetime.now()
        response_text = f"The current time is {now.strftime('%H:%M')}."
    elif 'open nptel'in command:
        open_edge_url("https://nptel.ac.in/")
        response_text = "Opening NPTEL."
    elif 'calculate' in command:
        expression = command.replace("calculate", "").strip()
        if expression:
            response_text = calculate(expression)
        else:
            response_text = "Please provide a calculation."
    elif 'search for' in command:
        query = command.replace("search for", "").strip()
        if query:
            search_google(query)
            response_text = f"Searching Google for {query}"
        else:
            response_text = "What would you like to search for?"
    
    eel.speak_from_python(response_text)

@eel.expose
def get_greeting():
    """Called by JS on startup."""
    return "Hello, I am Superman, your voice assistant. How can I help you today?"

@eel.expose
def exit_app():
    """Closes the application."""
    sys.exit(0)


print("Starting assistant... Open http://localhost:8000/index.html in your browser if it doesn't open automatically.")
eel.start('index.html', size=(500, 600), port=8000)