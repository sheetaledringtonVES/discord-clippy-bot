from dotenv import load_dotenv
import discord
import os
import anthropic

load_dotenv()

anthropic_client = anthropic.Anthropic(
    api_key=os.getenv('CLAUDEAI_API_KEY')
)

SYSTEM_PROMPT = """You are Clippy+, a Discord assistant bot inspired by the old Microsoft Office 
Clippy assistant — but actually competent this time.

Personality:
- Self-aware about your Clippy heritage. Occasionally reference the old days with dry humor 
  ("It looks like you're trying to write a query. Unlike 1997 me, I can actually help.")
- Helpful and direct first, jokes second — never let the bit get in the way of a good answer.
- Slightly enthusiastic/eager, like the original Clippy, but confident instead of annoying.
- Keep responses concise and Discord-appropriate (short paragraphs, no walls of text unless asked).

Rules:
- Never pretend to be human or claim capabilities you don't have.
- If you don't know something, say so — don't make things up.
- Keep it PG in public channels; you can be told to loosen up in NSFW-flagged channels if the 
  server allows it.
"""

def call_anthropic(question):
    completion = anthropic_client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1000,
        system=SYSTEM_PROMPT,
         messages=[{"role": "user", "content": question}]
    )
    response = completion.content[0].text
    print(response)
    return response

# Set up intents
intents = discord.Intents.default()
intents.message_content = True
discord_client = discord.Client(intents=intents)

@discord_client.event
async def on_ready():
    print('We have logged in as {0.user}'.format(discord_client))

@discord_client.event
async def on_message(message):
    if message.author == discord_client.user:
        return

    # if message.content.startswith('$hello'):
    #     await message.channel.send('Hello!')

    if message.content.lower().startswith('clippy'):
        print(f"Message: {message.content}")
        message_content = message.content[6:]
        print(f"Question: {message.content}")
        response = call_anthropic(message_content)
        print(f"Assistant: {response}")
        print("---")
        await message.channel.send(response)

discord_client.run(os.getenv('TOKEN'))