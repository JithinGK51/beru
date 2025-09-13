# 🤖 Beru AI - Advanced AI Assistant

**Beru AI** is a sophisticated, human-like artificial intelligence assistant that can talk, listen, see, learn, and perform system tasks. Built with advanced machine learning, computer vision, and natural language processing capabilities.

## ✨ Features

### 🗣️ **Speech & Communication**
- **Natural Voice**: Male adult voice with customizable speed and volume
- **Speech Recognition**: Listen and understand voice commands
- **Text-to-Speech**: Respond verbally to user inputs
- **Conversation Memory**: Remember and learn from conversations

### 👁️ **Computer Vision**
- **Face Detection**: Recognize and track faces in real-time
- **Emotion Analysis**: Analyze facial expressions and emotions
- **Object Recognition**: Detect and classify objects in the environment
- **Visual Learning**: Learn patterns and contexts from visual input
- **Camera Integration**: Real-time video processing and analysis

### 🧠 **Advanced AI Brain**
- **Neural Networks**: Deep learning for decision making
- **Memory System**: Short-term and long-term memory management
- **Pattern Learning**: Learn from interactions and improve responses
- **Emotional Intelligence**: Understand and respond to emotional context
- **Personality Traits**: Configurable personality characteristics

### 🖥️ **System Automation**
- **Application Control**: Open and close applications
- **System Monitoring**: Monitor CPU, memory, and disk usage
- **Screenshot Capture**: Take and save screenshots
- **File Management**: Navigate and manage files
- **Cross-Platform**: Works on Windows, macOS, and Linux

### 🎨 **Modern GUI**
- **Dark Theme**: Beautiful dark mode interface
- **Real-time Updates**: Live system status and brain information
- **Interactive Controls**: Easy-to-use buttons and controls
- **Responsive Design**: Adapts to different screen sizes

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- Webcam (for vision features)
- Microphone (for voice input)
- Speakers/Headphones (for voice output)

### Step 1: Clone the Repository
```bash
git clone <repository-url>
cd beru-ai
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run Beru AI

#### **Option A: Easy Launchers (Recommended)**
- **Windows**: Double-click `run_beru.bat`
- **Linux/Mac**: Run `./run_beru.sh` in terminal

#### **Option B: Command Line**
```bash
# Run the simplified Beru AI (recommended - works without complex dependencies)
python beru_ai_simple.py

# Or run the main controller
python main.py
```

**Note**: Make sure to run `chmod +x run_beru.sh` on Linux/Mac to make the shell script executable.

## 📖 Usage

### Starting Beru AI

#### **Option 1: Main Controller (Recommended)**
```bash
python main.py
```
1. Automatically initializes all systems
2. Runs background monitoring and learning
3. Launches GUI automatically
4. Provides console mode for advanced users

#### **Option 2: Individual Components**
```bash
python beru_ai_enhanced.py
```
1. Run the main script
2. Wait for initialization to complete
3. Click "Start Listening" to begin voice interaction
4. Speak your commands or questions

### Voice Commands Examples

#### **Basic Interaction**
- "Hello Beru" - Greet the AI
- "How are you?" - Check AI status
- "What can you do?" - Learn about capabilities

#### **System Control**
- "Open notepad" - Launch Notepad
- "Close calculator" - Close Calculator app
- "Take a screenshot" - Capture screen and save to OneDrive folder
- "Take photo" - Capture photo using camera and save to OneDrive folder
- "Record video [duration]" - Record video for specified duration (e.g., "Record video 30" for 30 seconds)
- "Shutdown" / "Turn off" - Initiate system shutdown
- "Restart" / "Reboot" - Initiate system restart
- "Sleep" / "Suspend" - Put system to sleep
- "Hibernate" - Hibernate system
- "Cancel shutdown" - Abort pending shutdown action
- "Cancel restart" - Abort pending restart action
- "Cancel sleep" - Prevent system from sleeping
- "Cancel system action" - Abort any pending system action
- "System cleanup" - Perform system maintenance
- "Show system status" - Display system information

#### **Vision Commands**
- "What do you see?" - Get visual analysis
- "Who is in the room?" - Face detection
- "Describe the scene" - Scene analysis

### GUI Controls
- **Start/Stop Listening**: Control voice recognition
- **Toggle Vision**: Enable/disable camera feed
- **Quick Actions**: Fast access to common applications
- **Real-time Status**: Monitor system and AI status

### Console Mode Commands (Main Controller)
- **`help`**: Show available commands
- **`status`**: Show system status
- **`vision`**: Show vision system status
- **`brain`**: Show brain system status
- **`system`**: Show system information
- **`test`**: Run system tests
- **`open <app>`**: Open application
- **`close <app>`**: Close application
- **`screenshot`**: Take screenshot

### Main Controller Features
- **🔄 Automatic System Coordination**: All systems start and run automatically
- **📊 Real-time Monitoring**: Background monitoring of vision, brain, and system health
- **💾 Auto-save**: Automatically saves brain knowledge and configuration
- **🎛️ Configuration Management**: Loads and saves settings from `beru_config.json`
- **🖥️ Dual Mode**: GUI mode for normal use, console mode for advanced users
- **🚨 Error Handling**: Graceful error handling and system recovery
- **⚡ Background Processing**: Vision analysis and learning happen automatically

### Enhanced System Control Features
- **🎯 Smart Cancel Commands**: Cancel specific system actions (shutdown, restart, sleep) with voice commands
- **📁 OneDrive Integration**: All screenshots, photos, and videos automatically save to OneDrive folder
- **🔊 Voice Confirmation**: Beru AI verbally confirms every command completion with clear announcements
- **🧠 Self-Learning**: Learn new commands and improve responses through voice interaction
- **🌐 Network Monitoring**: Real-time network speed and status monitoring with voice reporting

## 🏗️ Architecture

### Core Systems
1. **Simplified Beru AI** (`beru_ai_simple.py`) - **RECOMMENDED**
   - **NEW!** Streamlined version that works without complex dependencies
   - Full voice interaction (speech synthesis and recognition)
   - Basic computer vision with OpenCV
   - AI brain system with learning capabilities
   - System automation for opening/closing applications
   - Modern GUI interface

2. **Main Controller** (`main.py`)
   - Coordinates the simplified Beru AI system
   - Provides background monitoring and system health checks
   - Handles configuration and graceful shutdown

3. **Simplified Vision System** (`vision_system_simple.py`)
   - Basic computer vision using OpenCV only
   - Face detection using built-in cascade classifiers
   - Object detection using contour analysis

4. **Brain System** (`brain_system.py`)
   - Neural networks and machine learning
   - Memory management and learning
   - Emotional intelligence and personality

5. **System Automation** (`system_automation.py`)
   - Application control and system tasks
   - Cross-platform compatibility
   - Task automation and monitoring

### Data Flow
```
User Input → Speech Recognition → Brain Processing → Response Generation → Speech Synthesis
     ↓
Vision Input → Scene Analysis → Context Integration → Enhanced Responses
     ↓
System Commands → Automation Engine → Task Execution → Status Updates
     ↓
Main Controller → System Coordination → Background Processing → Health Monitoring
```

## 🔧 Configuration

### Voice Settings
- **Rate**: Speech speed (default: 180)
- **Volume**: Audio level (default: 0.9)
- **Voice Type**: Male voice selection

### AI Personality
- **Friendliness**: How warm and welcoming responses are
- **Helpfulness**: Willingness to assist with tasks
- **Creativity**: Originality in responses
- **Patience**: Tolerance for repeated questions

### Vision Settings
- **Camera Index**: Select camera device
- **Detection Confidence**: Face detection threshold
- **Memory Size**: Number of visual memories to store

## 🧪 Advanced Features

### Learning Capabilities
- **Pattern Recognition**: Learn from user interactions
- **Context Awareness**: Understand conversation flow
- **Adaptive Responses**: Improve over time
- **Memory Consolidation**: Transfer short-term to long-term memory

### Customization
- **Custom Shortcuts**: Add your own application shortcuts
- **API Integration**: Connect external services (when you provide APIs)
- **Plugin System**: Extend functionality with custom modules

### Performance Monitoring
- **Real-time Metrics**: CPU, memory, and disk usage
- **AI Performance**: Learning rate and pattern success
- **System Health**: Application status and automation history

## 🐛 Troubleshooting

### Common Issues

#### **Speech Recognition Not Working**
- Check microphone permissions
- Ensure good audio quality
- Try adjusting energy threshold

#### **Camera Not Accessible**
- Verify webcam permissions
- Check if another application is using the camera
- Try different camera index

#### **Dependencies Installation Issues**
- Update pip: `pip install --upgrade pip`
- Install system dependencies (especially for OpenCV)
- Use virtual environment for isolation

#### **Performance Issues**
- Close unnecessary applications
- Reduce vision processing frequency
- Monitor system resources

### Debug Mode
Enable detailed logging by setting environment variable:
```bash
export BERU_DEBUG=1
python beru_ai_simple.py
```

## 🔮 Future Enhancements

### Planned Features
- **Multi-language Support**: International language processing
- **Cloud Integration**: Sync learning across devices
- **Mobile App**: iOS and Android versions
- **API Ecosystem**: Third-party integrations
- **Advanced NLP**: Better conversation understanding

### Custom Development
- **Plugin Architecture**: Easy feature extensions
- **API Documentation**: Comprehensive developer guides
- **Community Contributions**: Open-source collaboration

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🤝 Contributing

We welcome contributions! Please see our contributing guidelines for more information.

### How to Contribute
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📞 Support

### Getting Help
- **Documentation**: Check this README and code comments
- **Issues**: Report bugs on GitHub Issues
- **Discussions**: Join community discussions
- **Email**: Contact the development team

### Community
- **GitHub**: Main repository and discussions
- **Discord**: Community chat and support
- **Wiki**: Extended documentation and tutorials

## 🙏 Acknowledgments

- **OpenAI**: For inspiration and AI concepts
- **OpenCV**: Computer vision capabilities
- **PyTorch**: Neural network framework
- **CustomTkinter**: Modern GUI framework
- **Open Source Community**: All contributors and libraries

---

**Beru AI** - Your intelligent companion for the digital world! 🤖✨

*Built with ❤️ and advanced AI technology*
