import re

name = input("What's your name? ").strip()

if matches := re.search(r"^(.(.+)), *(.+)$", name):
    name = matches.group(2) + " " + matches.group(1)

print(f"hello, {name}")


print(matches.groups())


url = input("URL: ").strip()

matches = re.search(
    r"^https?://(?:www\.)?twitter\.com/([a-z0-9]+)",
    url,
    re.IGNORECASE
)

if matches:
    print(f"Username:", matches.group(1))