"""Quick script to create SIP trunk without prompts"""
import os
import asyncio
from dotenv import load_dotenv
from livekit import api

load_dotenv(".env.local")

LIVEKIT_URL = os.getenv("LIVEKIT_URL", "").replace("wss://", "https://")
LIVEKIT_API_KEY = os.getenv("LIVEKIT_API_KEY")
LIVEKIT_API_SECRET = os.getenv("LIVEKIT_API_SECRET")
TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_PHONE_NUMBER = os.getenv("TWILIO_PHONE_NUMBER", "+16367250448")
TWILIO_TERMINATION_URI = "zrf.pstn.twilio.com"

async def main():
    print("Creating SIP trunk...")
    lk_api = api.LiveKitAPI(LIVEKIT_URL, LIVEKIT_API_KEY, LIVEKIT_API_SECRET)
    
    try:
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
        print(f"✅ New Trunk ID: {trunk.sip_trunk_id}")
    except Exception as e:
        print(f"Error: {e}")
        # List existing trunks
        print("Listing existing trunks...")
        trunks = await lk_api.sip.list_sip_outbound_trunk(api.ListSIPOutboundTrunkRequest())
        for t in trunks.items:
            print(f"  - {t.name}: {t.sip_trunk_id} (address: {t.address})")
    finally:
        await lk_api.aclose()

asyncio.run(main())
