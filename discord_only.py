from dotenv import load_dotenv
import discord
import os

#load environment variables from .env file
load_dotenv()

#setup intents
intents = discord.Intents.default()
intents.message_content = True #ensure that your bot can read message content

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'We have logged in as {client.user}'.format(client))

@client.event
async def on_message(message):
        if message.author == client.user:
            return

        if message.content.startswith('$hello'):
            await message.channel.send('hello')

client.run(os.getenv('TOKEN'))                                            
