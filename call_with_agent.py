"""
Outbound Call with AI Agent - Using Twilio API + LiveKit

This script:
1. Creates a LiveKit room
2. Starts your AI agent in that room
3. Calls the phone number via Twilio
4. Connects the call to LiveKit via WebSocket
"""

import os
import asyncio
import time
from dotenv import load_dotenv
from twilio.rest import Client
from livekit import api

load_dotenv(".env.local")

# Twilio credentials
TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_PHONE_NUMBER = os.getenv("TWILIO_PHONE_NUMBER")

# LiveKit credentials
LIVEKIT_URL = os.getenv("LIVEKIT_URL", "").replace("wss://", "https://")
LIVEKIT_WS_URL = os.getenv("LIVEKIT_URL", "")
LIVEKIT_API_KEY = os.getenv("LIVEKIT_API_KEY")
LIVEKIT_API_SECRET = os.getenv("LIVEKIT_API_SECRET")


def generate_token(room_name: str, identity: str) -> str:
    """Generate a LiveKit access token"""
    token = api.AccessToken(LIVEKIT_API_KEY, LIVEKIT_API_SECRET)
    token.with_identity(identity)
    token.with_name(f"Caller")
    token.with_grants(api.VideoGrants(
        room_join=True,
        room=room_name,
    ))
    return token.to_jwt()


async def make_call_with_agent(to_number: str):
    """
    Make an outbound call and connect it to the AI agent.
    """
    
    print(f"📞 Making call to {to_number}")
    
    # Create unique room name
    room_name = f"call-{int(time.time())}"
    
    # Initialize LiveKit API
    lk_api = api.LiveKitAPI(
        LIVEKIT_URL,
        LIVEKIT_API_KEY,
        LIVEKIT_API_SECRET
    )
    
    try:
        # Step 1: Create the LiveKit room
        print(f"🏠 Creating room: {room_name}")
        room = await lk_api.room.create_room(
            api.CreateRoomRequest(name=room_name)
        )
        print(f"   ✅ Room created")
        
        # Step 2: Generate token for the caller
        caller_token = generate_token(room_name, f"phone-{to_number}")
        
        # Step 3: Make the Twilio call with TwiML that connects to LiveKit
        print(f"📱 Initiating Twilio call...")
        
        twilio_client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
        
        # Create TwiML that connects the call to LiveKit via SIP
        # Using Twilio's <Stream> to send audio to LiveKit
        livekit_sip_uri = LIVEKIT_WS_URL.replace("wss://", "").replace("ws://", "")
        
        twiml = f'''<?xml version="1.0" encoding="UTF-8"?>
<Response>
    <Say>Connecting you now, please hold.</Say>
    <Dial>
        <Sip>{room_name}@{livekit_sip_uri}</Sip>
    </Dial>
</Response>'''
        
        call = twilio_client.calls.create(
            to=to_number,
            from_=TWILIO_PHONE_NUMBER,
            twiml=twiml
        )
        
        print(f"   ✅ Call initiated!")
        print(f"   Call SID: {call.sid}")
        print(f"   Room: {room_name}")
        print(f"\n🎤 Your AI agent will handle the call!")
        print(f"\n⏳ Waiting for call... Press Ctrl+C to end")
        
        # Keep the script running
        while True:
            await asyncio.sleep(1)
            # Check call status
            call = twilio_client.calls(call.sid).fetch()
            if call.status in ["completed", "failed", "busy", "no-answer", "canceled"]:
                print(f"\n📞 Call ended: {call.status}")
                break
                
    except KeyboardInterrupt:
        print("\n👋 Ending...")
    finally:
        await lk_api.aclose()


async def main():
    target = input("Enter phone number to call (e.g., +916389055071): ")
    
    if not target.startswith("+"):
        print("⚠️ Phone number should start with + and country code")
        return
    
    print("\n" + "=" * 50)
    print("🚀 Outbound Call with AI Agent")
    print("=" * 50 + "\n")
    
    await make_call_with_agent(target)


if __name__ == "__main__":
    asyncio.run(main())
