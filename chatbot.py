from flask import Flask, render_template
from flask_socketio import SocketIO, send

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key'
socketio = SocketIO(app)

chatbot_responses = {
    "hi": "Hello! Iam chat Bot, How can I assist you today?",
    "what's your favorite holiday tradition": "I don't celebrate holidays, but I've heard that many people enjoy decorating their homes for Christmas!",
    "can you write a poem": "Certainly! Here's a little poem: 'In the digital realm where bytes do dance, I assist with queries, given the chance.'",
    "what's your favorite childhood memory": "I don't have memories, but I can help you with nostalgic stories or information!",
    "how do you stay updated": "I rely on updates from my developers to stay current with new information and improvements.",
    "what's the best way to stay motivated": "Setting clear goals and celebrating small achievements can help keep you motivated!",
    "can you give me a motivational quote": "Absolutely! Here's one: 'The only way to do great work is to love what you do.' - Steve Jobs",
    "what's your favorite type of movie": "I don't watch movies, but I know action and comedy are quite popular among many people!",
    "can you recommend a book": "I'd recommend 'To Kill a Mockingbird' by Harper Lee. It's a classic that many people love!",
    "what's the most interesting fact you know": "Here's an interesting fact: Octopuses have three hearts and blue blood!",
    "what's the best way to achieve goals": "Breaking your goals into smaller tasks and staying consistent can lead to achieving them!",
    "do you have any pets": "I don't have pets, but I can provide information on caring for different animals!",
    "what's the most exciting technology right now": "Artificial Intelligence and quantum computing are very exciting fields with lots of potential!",
    "what's your favorite kind of weather": "I don't experience weather, but many people enjoy sunny and mild conditions!",
    "can you solve puzzles": "I can help with many types of puzzles, including logic and word puzzles!",
    "what's the best way to learn a new skill": "Practice regularly and seek feedback to improve and master a new skill!",
    "how do you handle difficult questions": "I analyze the question and use available data to provide the best possible response!",
    "what's the most popular trend right now": "Trends can vary, but currently, sustainability and digital innovation are popular topics!",
    "what's the best way to stay healthy": "Eating a balanced diet, exercising regularly, and getting enough sleep are key to staying healthy!",
    "what's the latest in science": "Advancements in areas like space exploration and biotechnology are making headlines these days!",
    "can you help with creative writing": "I'd be happy to help with creative writing! Let me know what you're working on.",
    "what's the best way to manage stress": "Practicing mindfulness, exercising, and talking to friends or a professional can help manage stress."
}

@app.route('/')
def index():
    return render_template('chat.html')  # This refers to the HTML file above

# Handle messages sent from client
@socketio.on('message')
def handleMessage(msg):
    print(f"Message: {msg}")
    
    # Check for predefined chatbot responses
    lower_msg = msg.lower()
    response = chatbot_responses.get(lower_msg, "I'm sorry, I don't understand that.")
    
    # Send chatbot response
    send(response)

if __name__ == '__main__':
    socketio.run(app, debug=True)
