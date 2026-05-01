import os
from datetime import datetime
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

response = client.chat.completions.create(
    model="gpt-5-mini",
    messages=[
        {"role": "user", "content": "Erstelle eine kurze lustige Axolotl News mit Titel und Text."}
    ]
)

text = response.choices[0].message.content

title = text.split("\n")[0]
description = "\n".join(text.split("\n")[1:])

item = f"""
<item>
  <title>{title}</title>
  <description>{description}</description>
  <pubDate>{datetime.utcnow().strftime('%a, %d %b %Y %H:%M:%S GMT')}</pubDate>
</item>
"""

with open("rss.xml", "r") as f:
    content = f.read()

content = content.replace("</channel>", item + "\n</channel>")

with open("rss.xml", "w") as f:
    f.write(content)
