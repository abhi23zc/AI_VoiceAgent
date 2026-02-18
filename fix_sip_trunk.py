"""
Fix SIP Outbound Trunk for Twilio

The trunk address format should be: sip.twilio.com (not account-sid.pstn.twilio.com)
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
SIP_OUTBOUND_TRUNK_ID = os.getenv("SIP_OUTBOUND_TRUNK_ID")


async def delete_and_recreate_trunk():
    """Delete old trunk and create a new one with correct settings"""
    
    print("🔧 Fixing SIP Outbound Trunk for Twilio...")
    
    lk_api = api.LiveKitAPI(
        LIVEKIT_URL,
        LIVEKIT_API_KEY,
        LIVEKIT_API_SECRET
    )
    
    try:
        # Delete old trunk if exists
        if SIP_OUTBOUND_TRUNK_ID:
            print(f"🗑️  Deleting old trunk: {SIP_OUTBOUND_TRUNK_ID}")
            try:
                await lk_api.sip.delete_sip_trunk(
                    api.DeleteSIPTrunkRequest(sip_trunk_id=SIP_OUTBOUND_TRUNK_ID)
                )
                print("   ✅ Deleted")
            except Exception as e:
                print(f"   ⚠️ Could not delete: {e}")
        
        # Create new trunk with correct Twilio SIP settings
        # Using the correct Twilio Programmable Voice SIP domain
        print("\n📞 Creating new trunk with correct Twilio SIP settings...")
        
        trunk = await lk_api.sip.create_sip_outbound_trunk(
            api.CreateSIPOutboundTrunkRequest(
                trunk=api.SIPOutboundTrunkInfo(
                    name="Twilio Voice",
                    # Correct Twilio SIP hostname - just the domain
                    address="sip.twilio.com",
                    numbers=[TWILIO_PHONE_NUMBER],
                    auth_username=TWILIO_ACCOUNT_SID,
                    auth_password=TWILIO_AUTH_TOKEN,
                )
            )
        )
        
        print("\n✅ New trunk created!")
        print("=" * 50)
        print(f"🔑 NEW TRUNK ID: {trunk.sip_trunk_id}")
        print("=" * 50)
        print("\n📝 Update your .env.local file:")
        print(f"   SIP_OUTBOUND_TRUNK_ID={trunk.sip_trunk_id}")
        
        return trunk.sip_trunk_id
        
    finally:
        await lk_api.aclose()


if __name__ == "__main__":
    asyncio.run(delete_and_recreate_trunk())
