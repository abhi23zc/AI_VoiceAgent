"""
Update SIP Outbound Trunk with correct Twilio Termination URI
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

# The correct Twilio Termination SIP URI
TWILIO_TERMINATION_URI = "zrf.pstn.twilio.com"


async def recreate_trunk():
    """Recreate the trunk with correct settings"""
    
    print("🔧 Updating SIP Outbound Trunk...")
    print(f"   Termination URI: {TWILIO_TERMINATION_URI}")
    
    lk_api = api.LiveKitAPI(
        LIVEKIT_URL,
        LIVEKIT_API_KEY,
        LIVEKIT_API_SECRET
    )
    
    try:
        # Delete old trunk
        old_trunk_id = os.getenv("SIP_OUTBOUND_TRUNK_ID")
        if old_trunk_id:
            print(f"\n🗑️  Deleting old trunk: {old_trunk_id}")
            try:
                await lk_api.sip.delete_sip_trunk(
                    api.DeleteSIPTrunkRequest(sip_trunk_id=old_trunk_id)
                )
                print("   ✅ Deleted")
            except Exception as e:
                print(f"   ⚠️ Could not delete: {e}")
        
        # Create new trunk with correct Twilio Termination URI
        print(f"\n📞 Creating trunk with: {TWILIO_TERMINATION_URI}")
        
        trunk = await lk_api.sip.create_sip_outbound_trunk(
            api.CreateSIPOutboundTrunkRequest(
                trunk=api.SIPOutboundTrunkInfo(
                    name="Twilio Outbound",
                    address=TWILIO_TERMINATION_URI,
                    numbers=[TWILIO_PHONE_NUMBER],
                    auth_username=TWILIO_ACCOUNT_SID,
                    auth_password=TWILIO_AUTH_TOKEN,
                )
            )
        )
        
        print("\n✅ Trunk created successfully!")
        print("=" * 50)
        print(f"🔑 TRUNK ID: {trunk.sip_trunk_id}")
        print("=" * 50)
        print(f"\n📝 Update .env.local:")
        print(f"   SIP_OUTBOUND_TRUNK_ID={trunk.sip_trunk_id}")
        
        return trunk.sip_trunk_id
        
    finally:
        await lk_api.aclose()


if __name__ == "__main__":
    asyncio.run(recreate_trunk())
