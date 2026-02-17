# This example requires the 'message_content' intent.
from dotenv import load_dotenv
import os
import discord
import random 

intents = discord.Intents.default()
intents.message_content = True
STICKBUG_URL = "https://images-ext-1.discordapp.net/external/CksWJhE5gCguhvrkBmvy3kyCNcWCWc5eOt-HujU73MQ/https/media.tenor.com/XQYp7plR62gAAAPo/stick-bug-get-stickbugged-lol.mp4"
GREEN_URL = "https://www.youtube.com/watch?v=nRZirOgj2RI"
client = discord.Client(intents=intents)

load_dotenv()
API_KEY = os.getenv('API_KEY')

@client.event
async def on_ready():
    print(f'We have logged in as {client.user}')

@client.event
async def on_message(message):
    if message.author == client.user:
        return
 
    if message.content.contains("green"):
        await message.channel.send(GREEN_URL)
    elif message.author.name.startswith("GroceryBot") and random.random() < 0.05:
        await message.channel.send(STICKBUG_URL)
client.run(API_KEY)
