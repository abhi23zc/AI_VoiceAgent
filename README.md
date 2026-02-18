# 🤖 AI Voice Agent - Outbound Calling System

<div align="center">

![Python](https://img.shields.io/badge/python-3.12+-blue.svg)
![LiveKit](https://img.shields.io/badge/LiveKit-Agents-green.svg)
![Twilio](https://img.shields.io/badge/Twilio-SIP-red.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

**An intelligent AI voice agent that makes outbound phone calls using LiveKit and Twilio**

[Features](#-features) • [Demo](#-demo) • [Installation](#-installation) • [Usage](#-usage) • [Configuration](#-configuration) • [Documentation](#-documentation)

</div>

---

## 📋 Overview

This project implements an AI-powered voice agent named **Sia** that can make outbound phone calls to any number. Built with LiveKit Agents and Twilio, it creates natural, human-like conversations over the phone. Perfect for customer outreach, appointment reminders, surveys, or any automated calling needs.

### What Makes This Special?

- 🎯 **Natural Conversations**: Sia speaks like a real human, not a robotic assistant
- 📞 **Outbound Calling**: Make calls to any phone number programmatically
- 🌍 **Global Reach**: Call numbers worldwide (US, India, and more)
- 🔊 **High-Quality Voice**: Powered by Cartesia TTS for natural speech
- 🎤 **Real-time Processing**: LiveKit for low-latency voice interactions
- 🔌 **Easy Integration**: Simple Python scripts to make calls

---

## ✨ Features

### Core Capabilities

- ✅ **Outbound Phone Calls** - Initiate calls to any verified phone number
- ✅ **AI Voice Agent (Sia)** - Natural, conversational AI with personality
- ✅ **Real-time Voice Processing** - LiveKit for ultra-low latency
- ✅ **Speech-to-Text** - Deepgram for accurate transcription
- ✅ **Text-to-Speech** - Cartesia for natural voice synthesis
- ✅ **Voice Activity Detection** - Silero VAD for turn detection
- ✅ **SIP Trunk Integration** - Twilio SIP for phone connectivity
- ✅ **Multi-language Support** - Configurable for different languages

### Technical Stack

| Component | Technology |
|-----------|-----------|
| **AI Framework** | LiveKit Agents |
| **Voice Provider** | Twilio (SIP) |
| **Speech-to-Text** | Deepgram |
| **Text-to-Speech** | Cartesia |
| **VAD** | Silero |
| **Language** | Python 3.12+ |
| **Package Manager** | uv |

---

## 🎬 Demo

### How It Works

```
┌─────────────┐      ┌──────────────┐      ┌─────────────┐
│   Python    │─────▶│   LiveKit    │─────▶│   Twilio    │
│   Script    │      │   Agent      │      │   SIP       │
└─────────────┘      └──────────────┘      └─────────────┘
                            │                      │
                            │                      │
                            ▼                      ▼
                     ┌──────────────┐      ┌─────────────┐
                     │  AI Models   │      │   Phone     │
                     │  (STT/TTS)   │      │   Network   │
                     └──────────────┘      └─────────────┘
```

1. **Script Execution**: Run `make_outbound_call.py` with a target number
2. **Room Creation**: LiveKit creates a virtual room for the call
3. **SIP Connection**: Twilio connects the phone number to the room
4. **Agent Joins**: Sia (AI agent) joins and starts the conversation
5. **Real-time Processing**: Speech is transcribed, processed, and responded to in real-time

---

## 🚀 Installation

### Prerequisites

- Python 3.12 or higher
- [uv](https://github.com/astral-sh/uv) package manager
- Twilio account with phone number
- LiveKit Cloud account (or self-hosted)
- API keys for Deepgram, Cartesia, and OpenAI

### Step 1: Clone the Repository

```bash
git clone https://github.com/abhi23zc/AI_VoiceAgent.git
cd AI_VoiceAgent
```

### Step 2: Install Dependencies

```bash
# Install uv if you haven't already
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install project dependencies
uv sync
```

### Step 3: Configure Environment Variables

Create a `.env.local` file in the project root:

```bash
# LiveKit Configuration
LIVEKIT_URL=wss://your-project.livekit.cloud
LIVEKIT_API_KEY=your_api_key
LIVEKIT_API_SECRET=your_api_secret

# Twilio Configuration
TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_PHONE_NUMBER=+1234567890

# SIP Trunk (will be auto-generated)
SIP_OUTBOUND_TRUNK_ID=your_trunk_id

# AI Service API Keys
DEEPGRAM_API_KEY=your_deepgram_key
CARTESIA_API_KEY=your_cartesia_key
OPENAI_API_KEY=your_openai_key
```

### Step 4: Set Up SIP Trunk

```bash
# Create and configure Twilio SIP trunk
uv run setup_sip_trunk.py
```

This will automatically:
- Create a SIP trunk in Twilio
- Configure it for LiveKit
- Update your `.env.local` with the trunk ID

---

## 💻 Usage

### Making Your First Call

#### 1. Start the Agent

In one terminal, start the LiveKit agent:

```bash
uv run agent.py dev
```

You should see:
```
🤖 Agent "Sia" is ready and waiting for calls...
```

#### 2. Make an Outbound Call

In another terminal, run the calling script:

```bash
uv run make_outbound_call.py
```

Enter the phone number when prompted:
```
Enter phone number to call (with country code, e.g., +919876543210): +1234567890
```

#### 3. Monitor the Call

The script will show:
```
📞 Initiating call to +1234567890
🏠 Creating LiveKit room: outbound-1234567890-1234567890
✅ Room created
🔗 Creating SIP participant
✅ Call initiated!
🎤 Your AI agent should now be talking to +1234567890
```

### Programmatic Usage

You can also integrate the calling functionality into your own scripts:

```python
import asyncio
from make_outbound_call import make_call

async def my_calling_app():
    # Make a call
    result = await make_call(
        to_number="+1234567890",
        from_number="+0987654321"  # Optional
    )
    
    print(f"Call initiated to {result['call_to']}")
    print(f"Room: {result['room_name']}")

asyncio.run(my_calling_app())
```

---

## ⚙️ Configuration

### Customizing the AI Agent

Edit `agent.py` to customize Sia's behavior:

```python
class Assistant(Agent):
    def __init__(self):
        super().__init__(
            instructions="""
            You are Sia, a real human calling someone on the phone.
            
            # Customize personality, tone, and behavior here
            """,
            model="gpt-4o-mini",  # Change AI model
            temperature=0.8,       # Adjust creativity
        )
```

### Voice Configuration

Change the voice in `agent.py`:

```python
tts = cartesia.TTS(
    voice="79a125e8-cd45-4c13-8a67-188112f4dd22",  # Voice ID
    language="en",  # Language code
)
```

Browse available voices at [Cartesia Voice Library](https://cartesia.ai/voices).

### Twilio Settings

For production use, upgrade your Twilio account to:
- Remove trial restrictions
- Call any number without verification
- Remove the "trial call" message

Visit: [Twilio Console → Billing](https://console.twilio.com/billing)

---

## 📚 Documentation

### Project Structure

```
AI_Voice_Agent/
├── agent.py                    # Main AI agent (Sia)
├── make_outbound_call.py       # Script to make calls
├── setup_sip_trunk.py          # SIP trunk setup
├── update_trunk.py             # Update trunk configuration
├── create_trunk_now.py         # Alternative trunk creation
├── pyproject.toml              # Project dependencies
├── .env.local                  # Environment variables (create this)
├── README.md                   # This file
└── OUTBOUND_CALLS.md          # Detailed calling guide
```

### Key Files

| File | Purpose |
|------|---------|
| `agent.py` | Defines Sia's personality, voice, and behavior |
| `make_outbound_call.py` | Initiates outbound calls to phone numbers |
| `setup_sip_trunk.py` | Creates and configures Twilio SIP trunk |
| `pyproject.toml` | Python dependencies and project metadata |
| `.env.local` | API keys and configuration (not in git) |

### API Reference

#### `make_call(to_number, from_number=None)`

Make an outbound call to a phone number.

**Parameters:**
- `to_number` (str): Target phone number with country code (e.g., "+919876543210")
- `from_number` (str, optional): Your Twilio number (defaults to env var)

**Returns:**
- `dict`: Call details including room_name, call_to, and participant_id

**Example:**
```python
result = await make_call("+1234567890")
print(result['room_name'])  # "outbound-1234567890-1234567890"
```

---

## 🔒 Security & Privacy

### Best Practices

- ✅ Never commit `.env.local` to version control
- ✅ Use environment variables for all sensitive data
- ✅ Rotate API keys regularly
- ✅ Implement rate limiting for production use
- ✅ Log calls for compliance and debugging
- ✅ Obtain consent before recording conversations

### Compliance

Ensure you comply with:
- **TCPA** (Telephone Consumer Protection Act) - US
- **GDPR** - European Union
- **Local regulations** in your jurisdiction

Always:
- Get consent before calling
- Provide opt-out mechanisms
- Respect do-not-call lists
- Disclose that calls are AI-powered (if required)

---

## 🌍 International Calling

### Supported Countries

This system can call numbers in most countries. Common examples:

| Country | Format | Example |
|---------|--------|---------|
| United States | +1XXXXXXXXXX | +12125551234 |
| India | +91XXXXXXXXXX | +919876543210 |
| United Kingdom | +44XXXXXXXXXX | +447911123456 |
| Australia | +61XXXXXXXXX | +61412345678 |

### Calling Rates

Rates vary by destination. Check [Twilio Pricing](https://www.twilio.com/voice/pricing) for details.

Typical rates:
- US: ~$0.013/min
- India: ~$0.017/min
- UK: ~$0.024/min

---

## 🐛 Troubleshooting

### Common Issues

#### "SIP_OUTBOUND_TRUNK_ID not set"

**Solution:** Run the trunk setup script:
```bash
uv run setup_sip_trunk.py
```

#### "Unable to create record: Phone number is not verified"

**Solution:** Verify the number in [Twilio Console](https://console.twilio.com/us1/develop/phone-numbers/manage/verified) or upgrade your account.

#### Agent not responding

**Solution:** 
1. Check that `agent.py dev` is running
2. Verify all API keys in `.env.local`
3. Check LiveKit dashboard for errors

#### Poor call quality

**Solution:**
1. Check your internet connection
2. Verify Deepgram and Cartesia API keys
3. Try a different voice model

### Debug Mode

Enable verbose logging:

```bash
# Set log level
export LIVEKIT_LOG_LEVEL=debug

# Run agent
uv run agent.py dev
```

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Setup

```bash
# Clone your fork
git clone https://github.com/yourusername/AI_VoiceAgent.git

# Create a branch
git checkout -b feature/my-feature

# Make changes and test
uv run agent.py dev

# Submit PR
```

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

Built with amazing open-source tools:

- [LiveKit](https://livekit.io/) - Real-time communication platform
- [Twilio](https://www.twilio.com/) - Phone connectivity
- [Deepgram](https://deepgram.com/) - Speech-to-text
- [Cartesia](https://cartesia.ai/) - Text-to-speech
- [OpenAI](https://openai.com/) - Language models

---

## 📞 Support

- **Documentation**: See [OUTBOUND_CALLS.md](OUTBOUND_CALLS.md) for detailed guides
- **Issues**: [GitHub Issues](https://github.com/abhi23zc/AI_VoiceAgent/issues)
- **Discussions**: [GitHub Discussions](https://github.com/abhi23zc/AI_VoiceAgent/discussions)

---

## 🗺️ Roadmap

- [ ] Add support for inbound calls
- [ ] Implement call recording and transcription
- [ ] Add webhook support for call events
- [ ] Create web dashboard for call management
- [ ] Add support for multiple languages
- [ ] Implement call analytics and reporting
- [ ] Add CRM integrations (Salesforce, HubSpot)
- [ ] Support for call transfers and conferencing

---

<div align="center">

**Made with ❤️ by Abhishek**

⭐ Star this repo if you find it helpful!

[Report Bug](https://github.com/abhi23zc/AI_VoiceAgent/issues) • [Request Feature](https://github.com/abhi23zc/AI_VoiceAgent/issues)

</div>
