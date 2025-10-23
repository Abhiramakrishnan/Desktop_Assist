import aiohttp
import asyncio
import json

async def send_to_rasa(user_text):
    rasa_url = "http://localhost:5005/webhooks/rest/webhook"
    headers = {"Content-Type": "application/json"}
    payload = json.dumps({"sender": "user", "message": user_text})

    async with aiohttp.ClientSession() as session:
        async with session.post(rasa_url, headers=headers, data=payload) as response:
            if response.status == 200:
                rasa_data = await response.json()
                if rasa_data:
                    return rasa_data[0]['text']  # Return the bot's response
                else:
                    return "No response from Rasa."
            else:
                return "Failed to connect to Rasa."
