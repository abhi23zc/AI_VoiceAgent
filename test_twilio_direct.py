"""
Direct Twilio call test - bypasses LiveKit SIP to verify Twilio works
"""

import os
from dotenv import load_dotenv
from twilio.rest import Client

load_dotenv(".env.local")

TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_PHONE_NUMBER = os.getenv("TWILIO_PHONE_NUMBER")

def make_direct_call(to_number: str):
    """Make a direct call through Twilio (not via LiveKit)"""
    
    print(f"📞 Making DIRECT Twilio call to {to_number}")
    print(f"   From: {TWILIO_PHONE_NUMBER}")
    
    client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
    
    # This will make a call and play a message
    call = client.calls.create(
        to=to_number,
        from_=TWILIO_PHONE_NUMBER,
        twiml='<Response><Say>Hello! This is a test call from your voice agent. The connection is working!</Say></Response>'
    )
    
    print(f"\n✅ Call initiated!")
    print(f"   Call SID: {call.sid}")
    print(f"   Status: {call.status}")
    print(f"\n📱 You should receive the call now!")
    
    return call


if __name__ == "__main__":
    target = input("Enter phone number to call (e.g., +916389055071): ")
    make_direct_call(target)
