# Outbound Calling with AI Agent

This guide shows you how to make **outbound calls** where your AI agent calls people.

## Quick Start

### 1. Make sure your agent is running

```bash
# Terminal 1: Run your agent
uv run agent.py dev
```

### 2. Make a call

```bash
# Terminal 2: Make the call
uv run make_outbound_call.py
```

Enter the phone number when prompted (e.g., `+919876543210` for India).

---

## How It Works

```
Your Script → LiveKit SIP → Twilio → Calls the person → AI Agent talks
```

1. **Script creates a LiveKit room** for the call
2. **LiveKit SIP calls the number** via Twilio
3. **Your AI agent joins** the room and talks to the person

---

## Requirements

### Twilio Setup

1. **Account SID & Auth Token** - Already in your `.env.local`
2. **Phone Number** - Your Twilio number (already have: `+16367250448`)
3. **Verified Caller IDs** (Trial accounts only):
   - Go to Twilio Console → **Verified Caller IDs**
   - Verify any number you want to call

### LiveKit Setup

You need to set up **SIP Outbound Trunk** in LiveKit:

1. Go to [LiveKit Cloud Dashboard](https://cloud.livekit.io)
2. Navigate to **SIP** → **Outbound Trunks**
3. Create a new outbound trunk:
   - **Name**: Twilio Outbound
   - **Trunk URI**: `sip:+16367250448@YOUR_TWILIO_DOMAIN.pstn.twilio.com`
   - **Auth**: Add your Twilio credentials
4. Save and copy the **Trunk ID**

---

## Configuration

Update your `.env.local`:

```env
# Twilio (already configured)
TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_PHONE_NUMBER=+16367250448

# LiveKit (already configured)
LIVEKIT_URL=wss://voiceagent-t5jdxv34.livekit.cloud
LIVEKIT_API_KEY=your_api_key
LIVEKIT_API_SECRET=your_api_secret
```

---

## Making Calls

### Simple Call

```python
import asyncio
from make_outbound_call import make_call

# Call a number
asyncio.run(make_call("+919876543210"))
```

### Batch Calling

Create a file `batch_calls.py`:

```python
import asyncio
from make_outbound_call import make_call

async def call_multiple_numbers():
    numbers = [
        "+919876543210",
        "+919876543211",
        "+919876543212",
    ]
    
    for number in numbers:
        print(f"\n📞 Calling {number}...")
        await make_call(number)
        await asyncio.sleep(60)  # Wait 1 minute between calls

asyncio.run(call_multiple_numbers())
```

---

## Trial Account Limitations

On Twilio trial accounts:
- ✅ Can call **verified numbers** only
- ✅ Calls include a trial message
- ❌ Cannot call unverified numbers

**To call any number**: Upgrade your Twilio account (add payment method).

---

## Troubleshooting

### "Invalid number" error
- Verify the number in Twilio Console (trial accounts)
- Make sure number includes country code (e.g., `+91` for India)

### "SIP trunk not found"
- Set up LiveKit SIP Outbound Trunk first
- Make sure trunk ID is correct

### Agent doesn't talk
- Make sure `agent.py dev` is running
- Check LiveKit logs for errors
- Verify API keys are correct

---

## Next Steps

1. **Set up LiveKit SIP Outbound Trunk** (see above)
2. **Verify phone numbers** you want to call (if on trial)
3. **Run your agent**: `uv run agent.py dev`
4. **Make calls**: `uv run make_outbound_call.py`
