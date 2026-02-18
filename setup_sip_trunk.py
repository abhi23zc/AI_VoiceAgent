"""
Setup SIP Outbound Trunk for Twilio

Run this ONCE to create the SIP trunk, then use the trunk ID in make_outbound_call.py
"""

import os
import asyncio
from dotenv import load_dotenv
from livekit import api

load_dotenv(".env.local")

LIVEKIT_URL = os.getenv("LIVEKIT_URL", "").replace("wss://", "https://")
LIVEKIT_API_KEY = os.getenv("LIVEKIT_API_KEY")
LIVEKIT_API_SECRET = os.getenv("LIVEKIT_API_SECRET")

# Twilio credentials
TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_PHONE_NUMBER = os.getenv("TWILIO_PHONE_NUMBER", "+16367250448")


async def create_outbound_trunk():
    """Create a SIP Outbound Trunk for Twilio"""
    
    print("🔧 Setting up SIP Outbound Trunk for Twilio...")
    print(f"   LiveKit URL: {LIVEKIT_URL}")
    print(f"   Twilio Phone: {TWILIO_PHONE_NUMBER}")
    
    lk_api = api.LiveKitAPI(
        LIVEKIT_URL,
        LIVEKIT_API_KEY,
        LIVEKIT_API_SECRET
    )
    
    try:
        # Create the outbound trunk
        # Twilio's SIP domain format: <account-sid>.pstn.twilio.com
        twilio_sip_domain = f"{TWILIO_ACCOUNT_SID}.pstn.twilio.com"
        
        trunk = await lk_api.sip.create_sip_outbound_trunk(
            api.CreateSIPOutboundTrunkRequest(
                trunk=api.SIPOutboundTrunkInfo(
                    name="Twilio Outbound",
                    address=twilio_sip_domain,
                    numbers=[TWILIO_PHONE_NUMBER],
                    auth_username=TWILIO_ACCOUNT_SID,
                    auth_password=TWILIO_AUTH_TOKEN,
                )
            )
        )
        
        print("\n✅ SIP Outbound Trunk created successfully!")
        print("=" * 50)
        print(f"🔑 TRUNK ID: {trunk.sip_trunk_id}")
        print("=" * 50)
        print("\n📝 Add this to your .env.local file:")
        print(f"   SIP_OUTBOUND_TRUNK_ID={trunk.sip_trunk_id}")
        
        return trunk.sip_trunk_id
        
    except Exception as e:
        if "already exists" in str(e).lower():
            print("\n⚠️  A trunk might already exist. Let me list existing trunks...")
            await list_trunks(lk_api)
        else:
            print(f"\n❌ Error creating trunk: {e}")
            raise
    finally:
        await lk_api.aclose()


async def list_trunks(lk_api=None):
    """List all existing SIP outbound trunks"""
    
    close_api = False
    if lk_api is None:
        lk_api = api.LiveKitAPI(
            LIVEKIT_URL,
            LIVEKIT_API_KEY,
            LIVEKIT_API_SECRET
        )
        close_api = True
    
    try:
        trunks = await lk_api.sip.list_sip_outbound_trunk(
            api.ListSIPOutboundTrunkRequest()
        )
        
        if trunks.items:
            print("\n📋 Existing Outbound Trunks:")
            for trunk in trunks.items:
                print(f"   - {trunk.name}: {trunk.sip_trunk_id}")
                print(f"     Address: {trunk.address}")
                print(f"     Numbers: {trunk.numbers}")
        else:
            print("\n📋 No outbound trunks found.")
            
    finally:
        if close_api:
            await lk_api.aclose()


async def main():
    print("=" * 50)
    print("🚀 LiveKit SIP Outbound Trunk Setup")
    print("=" * 50)
    
    choice = input("\nWhat would you like to do?\n1. Create new trunk\n2. List existing trunks\n\nEnter 1 or 2: ")
    
    if choice == "1":
        await create_outbound_trunk()
    elif choice == "2":
        await list_trunks()
    else:
        print("Invalid choice")


if __name__ == "__main__":
    asyncio.run(main())
