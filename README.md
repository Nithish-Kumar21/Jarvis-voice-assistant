# 🤖 Jarvis - Voice-Activated AI Assistant

A sophisticated voice-activated AI chatbot that can converse with users, perform various tasks, and learn from interactions. Built with Python using speech recognition and text-to-speech capabilities.

## ✨ Features

### 🎤 Voice Interaction
- **Speech Recognition**: Listen to user commands via microphone
- **Text-to-Speech**: Respond with a natural female voice
- **Continuous Listening**: Always-on assistant mode

### 🛠️ Core Capabilities
- **Music Control**: Play songs on YouTube (`play [song name]`)
- **Time Information**: Get current time (`what time is it?`)
- **Wikipedia Search**: Learn about topics (`tell me about [topic]`)
- **Entertainment**: Tell jokes and riddles
- **Help System**: Display available commands

### 🧠 Learning System
- **Adaptive Memory**: Learn new responses from user interactions
- **Knowledge Base**: Store question-answer pairs in structured format
- **Dynamic Expansion**: Grow capabilities through user training

## 🚀 Quick Start

### Prerequisites
- Python 3.7+
- Microphone for voice input
- Speakers for audio output

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Nithish-Kumar21/jarvis-voice-assistant.git
   cd jarvis-voice-assistant
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python main.py
   ```

### Usage
1. Say "Jarvis" to activate the assistant
2. Speak your command clearly
3. Jarvis will respond and execute your request

## 📁 Project Structure

```
jarvis-voice-assistant/
├── main.py              # Main application with voice commands
├── mem_process.py       # Standalone memory processing module
├── source code.py       # Simplified version for testing
├── Memory.txt           # Knowledge base with pre-programmed responses
├── requirements.txt     # Python dependencies
├── README.md           # Project documentation
├── .gitignore          # Git ignore file
└── LICENSE             # MIT License
```

## 🎯 Available Commands

| Command | Example | Description |
|---------|---------|-------------|
| Play Music | "Jarvis play Shape of You" | Plays song on YouTube |
| Get Time | "What time is it?" | Tells current time |
| Wikipedia | "Tell me about Albert Einstein" | Provides Wikipedia summary |
| Jokes | "Tell me a joke" | Shares a random joke |
| Help | "What can you do?" | Lists all available commands |

## 🧮 Learning Mode

When Jarvis doesn't understand a command, it enters learning mode:

1. **Unknown Command**: Jarvis asks for clarification
2. **Question Input**: Add new question variations
3. **Answer Input**: Provide the correct response
4. **Memory Update**: New knowledge is saved to `Memory.txt`

### Memory Format
Questions and answers are stored in pipe-delimited format:
```
question1|question2|question3|answer1|answer2|answer3
```

## 🔧 Configuration

### Voice Settings
- Default voice: Female (can be changed in code)
- Language: English (Google Speech Recognition)
- Wake word: "Jarvis"

### Memory File Structure
The `Memory.txt` file contains:
- Greetings and farewells
- Personal information about Jarvis
- Creator details
- Riddles and jokes
- Capability descriptions

## 🛠️ Dependencies

- **speech_recognition** - Voice input processing
- **pyttsx3** - Text-to-speech conversion
- **pywhatkit** - YouTube music playback
- **wikipedia** - Wikipedia API integration
- **pyjokes** - Joke generation
- **datetime** - Time and date functions
- **pprint** - Formatted output display

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

### Development Setup
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📝 Versions

- **main.py** - Full-featured version with memory integration
- **source code.py** - Simplified version for basic functionality
- **mem_process.py** - Standalone memory learning module
- **code.txt** - Alternative implementation

## 🔒 Troubleshooting

### Common Issues
1. **Microphone not detected**: Check microphone permissions
2. **Speech recognition errors**: Speak clearly and reduce background noise
3. **Import errors**: Ensure all dependencies are installed
4. **Memory file issues**: Check `Memory.txt` file permissions

### Performance Tips
- Use a quiet environment for better voice recognition
- Speak naturally but clearly
- Ensure stable internet connection for Wikipedia and YouTube features

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Nithish Kumar**
- GitHub: [Nithish-Kumar21](https://github.com/Nithish-Kumar21)
- Instagram: [@nithish_k21](https://www.instagram.com/nithish_k21/)

## 🙏 Acknowledgments

- Open-source community for the amazing libraries
- Google Speech Recognition API
- Wikipedia for knowledge base
- All contributors and users who help improve Jarvis

## 📊 Project Stats

- **Language**: Python
- **Lines of Code**: ~500+ lines
- **Dependencies**: 6 main libraries
- **Knowledge Base**: 23+ pre-programmed responses
- **Development Year**: 2022

---

⭐ **Star this repository if you find it helpful!**

🚀 **Feel free to fork and customize Jarvis for your needs!**
