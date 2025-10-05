\# 🎯 JARVIS Voice Assistant - Setup Guide

A powerful Python-based voice-controlled personal assistant with multiple functionalities including WhatsApp automation, weather updates, music playback, and AI-powered responses.

***Note: This project was developed on Windows. Some features (especially WhatsApp automation) may only work on Windows systems.***

## ✨ Features

- 🎤 **Voice Controlled** - Wake word activation
- 📱 **WhatsApp Automation** - Send messages & make calls
- 🌤️ **Weather Updates** - Real-time weather information  
- 🎵 **Music Playback** - YouTube integration
- 📝 **Essay Writing** - AI-powered essay generation (generates .doc files)
- 🔍 **Web Search** - Google search integration
- ⏰ **Time & Date** - Current time and date
- 🤖 **AI Chat** - OpenAI integration for questions

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Microphone
- Internet connection
- **Windows OS** (recommended for full functionality)

### Installation

1. **Download and extract the project** to your desired folder

2. **Install dependencies:**
```bash
# Install pipwin first
pip install pipwin

# Install PyAudio using pipwin
pipwin install pyaudio

# Install other dependencies
pip install -r requirements.txt

```
3. **Set up API keys:**

# open .env and fill in you api keys. 

Get free API keys from:

OpenRouter AI: https://openrouter.ai/ (for chatbot)

WeatherAPI: https://www.weatherapi.com/ (for weather)

YouTube Data API : https://console.cloud.google.com/ (for music)

Configure .env file:

env
chatbot_key=your_openrouter_api_key_here
weather_apikey=your_weatherapi_key_here
youtube_apikey=your_youtube_api_key_here
WhatsApp Setup (Optional but Windows-only):

Install WhatsApp from Microsoft Store

Log into your account

Ensure these images are in assets/ folder:

close_whatsapp.png (WhatsApp close button)

whatsapp_call.png (WhatsApp call button)
