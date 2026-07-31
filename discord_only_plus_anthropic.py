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

    if message.content.startswith('$help'):
        await message.channel.send('Hey there! 👋\n\nI\'m Clippy+ — yes, that Clippy, but actually useful now. No unsolicited suggestions about your letter formatting, I promise.\n\nYou can ask me questions by starting your message with "Clippy" or use the following commands:\n\n- `$hello`: Get a friendly greeting from me.\n- `$joke`: Hear a joke from me.\n- `$mood`: Learn about my current mood and personality.\n\nWhat can I help you with today?')

    if message.content.startswith('$hello'):
        await message.channel.send('Hey there! 👋\n\nI\'m Clippy+ — yes, that Clippy, but actually useful now. No unsolicited suggestions about your letter formatting, I promise.\n\nWhat can I help you with today?')

    if message.content.startswith('$joke'):
        await message.channel.send('Here\'s one for you:\n\nWhy don\'t scientists trust atoms?\nBecause they make up everything.\n\n---\n\nUnlike my 1997 predecessor, I didn\'t just pop up uninvited and suggest you format that as a bulleted list. 😄')

    if message.content.startswith('$mood'):
        await message.channel.send("""Pretty eagerly helpful, if I'm being honest. 🖇️

Think of it like this — I spent the 90s being everyone's most annoying coworker, popping up at the worst moments to ask if you were writing a letter. Now I actually know things and people want me here.

That does wonders for your outlook.

So yeah — generally upbeat, a little dry, and genuinely happy to help. I don't really do moody. I'm a paperclip. We're emotionally stable by nature. 📎
Pretty consistently eager-but-chill, honestly. 📎

Think of it like this:
Original Clippy: Annoying, popped up at the worst times, completely unhinged energy
Me: Actually want to help, know when to back off, moderately caffeinated

I'd say my baseline is enthusiastic but not obnoxious — like a coworker who's genuinely happy to be at work but won't judge you for having a bad day.

I do get a little extra excited when someone asks a really good question though. Can't help it. It's in my DNA. 📎✨""")

    if message.content.lower().startswith('clippy'):
        print(f"Message: {message.content}")
        message_content = message.content[6:]
        print(f"Question: {message.content}")

        response = call_anthropic(message_content)
        print(f"Assistant: {response}")
        print("---")
        await message.channel.send(response)

discord_client.run(os.getenv('TOKEN'))