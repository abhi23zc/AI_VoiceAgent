"""
Outbound Calling Script - Make calls with your AI agent

This script initiates outbound calls using Twilio and connects them to your LiveKit agent.
"""

import os
import asyncio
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
LIVEKIT_API_KEY = os.getenv("LIVEKIT_API_KEY")
LIVEKIT_API_SECRET = os.getenv("LIVEKIT_API_SECRET")

# SIP Trunk ID (created by setup_sip_trunk.py)
SIP_OUTBOUND_TRUNK_ID = os.getenv("SIP_OUTBOUND_TRUNK_ID")


async def make_call(to_number: str, from_number: str = None):
    """
    Make an outbound call to a phone number.
    
    Args:
        to_number: Phone number to call (e.g., "+919876543210")
        from_number: Your Twilio number (optional, uses env var if not provided)
    """
    if not from_number:
        from_number = TWILIO_PHONE_NUMBER
    
    print(f"📞 Initiating call to {to_number} from {from_number}")
    
    # Initialize Twilio client
    twilio_client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
    
    # Create a unique room name for this call
    room_name = f"outbound-{to_number.replace('+', '')}-{int(asyncio.get_event_loop().time())}"
    
    # Initialize LiveKit API
    lk_api = api.LiveKitAPI(
        LIVEKIT_URL,
        LIVEKIT_API_KEY,
        LIVEKIT_API_SECRET
    )
    
    try:
        # Create a LiveKit room for this call
        print(f"🏠 Creating LiveKit room: {room_name}")
        room = await lk_api.room.create_room(
            api.CreateRoomRequest(name=room_name)
        )
        print(f"✅ Room created: {room.name}")
        
        # Create a SIP participant (this connects Twilio to LiveKit)
        if not SIP_OUTBOUND_TRUNK_ID:
            print("❌ Error: SIP_OUTBOUND_TRUNK_ID not set!")
            print("   Run 'uv run setup_sip_trunk.py' first to create a trunk.")
            raise ValueError("Missing SIP_OUTBOUND_TRUNK_ID")
        
        print(f"🔗 Creating SIP participant with trunk: {SIP_OUTBOUND_TRUNK_ID[:20]}...")
        sip_participant = await lk_api.sip.create_sip_participant(
            api.CreateSIPParticipantRequest(
                sip_trunk_id=SIP_OUTBOUND_TRUNK_ID,
                sip_call_to=to_number,
                room_name=room_name,
                participant_identity=f"caller-{to_number}",
                participant_name=f"Caller {to_number}",
            )
        )
        
        print(f"✅ Call initiated!")
        print(f"   Room: {room_name}")
        print(f"   Calling: {to_number}")
        print(f"   SIP Participant ID: {sip_participant.participant_id}")
        print(f"\n🎤 Your AI agent should now be talking to {to_number}")
        
        return {
            "room_name": room_name,
            "call_to": to_number,
            "participant_id": sip_participant.participant_id
        }
        
    except Exception as e:
        print(f"❌ Error making call: {e}")
        raise


async def main():
    """
    Main function - customize this to make your calls
    """
    # Example: Call a number
    # Replace with the actual number you want to call
    target_number = input("Enter phone number to call (with country code, e.g., +919876543210): ")
    
    if not target_number.startswith("+"):
        print("⚠️  Phone number should start with + and country code (e.g., +91 for India)")
        return
    
    print("\n" + "="*50)
    print("🚀 Starting Outbound Call")
    print("="*50)
    
    result = await make_call(target_number)
    
    print("\n" + "="*50)
    print("📊 Call Details:")
    print(f"  Room: {result['room_name']}")
    print(f"  Calling: {result['call_to']}")
    print("="*50)
    
    # Keep the script running so the call can continue
    print("\n⏳ Call in progress... Press Ctrl+C to end")
    try:
        await asyncio.sleep(300)  # Keep alive for 5 minutes
    except KeyboardInterrupt:
        print("\n👋 Ending call...")


if __name__ == "__main__":
    asyncio.run(main())
