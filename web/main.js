
window.SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;

if (!window.SpeechRecognition) {
    alert("Sorry, your browser doesn't support speech recognition. Try Chrome or Edge.");
} else {
    const recognition = new SpeechRecognition();
    recognition.continuous = false;
    recognition.lang = 'en-US';
    recognition.interimResults = false;
    recognition.maxAlternatives = 1;

    const listenButton = document.getElementById('listen-btn');
    const exitButton = document.getElementById('exit-btn');
    const logBox = document.getElementById('log-box');

    
    function logText(text) {
        logBox.innerHTML += `<div>${text}</div>`;
        logBox.scrollTop = logBox.scrollHeight; 
    }

    
    function speakText(text, onEndCallback) {
        logText(`Assistant: ${text}`);
        const utterance = new SpeechSynthesisUtterance(text);

        
        if (onEndCallback) {
            utterance.onend = onEndCallback;
        }

        window.speechSynthesis.speak(utterance);
    }

    
    eel.expose(logText, 'log_from_python');
    eel.expose(speakText, 'speak_from_python');

    listenButton.addEventListener('click', () => {
        speakText("Listening...", () => {
            recognition.start();
        });
    });

    exitButton.addEventListener('click', () => {
        speakText("Goodbye!", () => {
            window.close();     
            eel.exit_app();     
        });
    });

    
    recognition.onresult = (event) => {
        const command = event.results[0][0].transcript;
        logText(`You said: ${command}`);
        
        eel.process_command(command.toLowerCase());
    };

    recognition.onerror = (event) => {
        speakText("Sorry, I did not understand that.");
        console.error("Speech recognition error:", event.error);
    };

    
    
    
    function performGreeting() {
        eel.get_greeting()().then(speakText);
    }


    function loadVoicesAndGreet() {
        const voices = speechSynthesis.getVoices();
        if (voices.length > 0) {
            
            performGreeting();
        } else {
            
            speechSynthesis.onvoiceschanged = () => {
                
                speechSynthesis.onvoiceschanged = null;
                
                performGreeting();
            };
        }
    }
    
    
    loadVoicesAndGreet();
}