
#!/usr/bin/python
# coding=utf-8
# Author github.com/Eltotiz

import requests
from bs4 import BeautifulSoup
from colorama import init, Fore, Style
import os
import fade

init(autoreset=True)

session = requests.session()
session.proxies = {
    'http': 'socks5h://127.0.0.1:9050',
    'https': 'socks5h://127.0.0.1:9050'
}

api_url = "https://api.ipify.org?format=json"

orange = "\x1b[38;2;255;165;0m"
purple = "\x1b[38;2;138;43;226m"


def clear():
    if os.name == "posix":
        os.system("clear")
    elif os.name == "nt":
        os.system("cls")


def check_status(url):
    try:
        response = session.get(url, timeout=20)

        if response.status_code == 200:
            print(Fore.GREEN + "   [+] " + Fore.WHITE + "Website is online")
        else:
            print(Fore.RED + "   [-] " + Fore.WHITE + "Website is down.")

    except requests.exceptions.Timeout:
        print(Fore.RED + "   [-] " + Fore.WHITE + "Connection timed out")
    except requests.exceptions.ConnectionError:
        print(Fore.RED + "   [-] " + Fore.WHITE + "Website is down.")
    except requests.exceptions.RequestException:
        print(Fore.RED + "   [-] " + Fore.WHITE + "Request failed")


def search():
    print()

    searchengine = "http://xmh57jrknzkhv6y3ls3ubitzfqnkrwxhopf5aygthi7d6rplyvk3noyd.onion/cgi-bin/omega/omega"

    try:
        response = session.get(
            searchengine,
            params={"P": query},
            timeout=30
        )
        response.raise_for_status()

    except requests.exceptions.RequestException:
        print(Fore.RED + "   [-] " + Fore.WHITE + "Search failed")
        return

    soup = BeautifulSoup(response.text, 'html.parser')
    td_elements = soup.find_all('td')

    for td in td_elements:
        for small_tag in td.find_all('small'):
            if 'matching' in small_tag.text:
                small_tag.extract()

        url_element = td.find('a')

        if url_element:
            url = url_element.get('href')
            description = td.get_text(" ", strip=True)
            description = description.replace(url, "").strip()

            print(Fore.GREEN + "[URL] " + Fore.WHITE + url)
            print(orange + "[DESCRIPTION] " + Fore.WHITE + description)
            print()


clear()
print("Starting TORSEARCH...")

try:
    responseIP = session.get(api_url, timeout=15)
    responseIP.raise_for_status()
    exit_ip = responseIP.json()['ip']

except (requests.exceptions.RequestException, ValueError, KeyError):
    exit_ip = "Unavailable"

clear()

banner = """
    *****************************************************************************

    ████████  ██████  ██████  ███████ ███████  █████  ██████   ██████ ██   ██
       ██    ██    ██ ██   ██ ██      ██      ██   ██ ██   ██ ██      ██   ██
       ██    ██    ██ ██████  ███████ █████   ███████ ██████  ██      ███████
       ██    ██    ██ ██   ██      ██ ██      ██   ██ ██   ██ ██      ██   ██
       ██     ██████  ██   ██ ███████ ███████ ██   ██ ██   ██  ██████ ██   ██

                         Created by github.com/eltotiz

    ****************************************************************************
"""

faded_text = fade.purplepink(banner)
print(faded_text)

print(
    Fore.LIGHTRED_EX + "   [!] TOR EXIT IP > " + exit_ip
)

print(purple + f"""   [!] Type "search <query>" or use 'help' for a list of commands.""")
print()

while True:
    try:
        command = input(purple + "   [TORSEARCH] > ").strip()

        if not command:
            continue

        elif command.startswith("search "):
            query = command[7:].strip()

            if query:
                search()
            else:
                print(Fore.RED + "   [-] " + Fore.WHITE + "Missing search query")

        elif command.startswith("check "):
            url = command[6:].strip()

            if url:
                check_status(url)
            else:
                print(Fore.RED + "   [-] " + Fore.WHITE + "Missing URL")

        elif command.lower() == "clear":
            clear()
        elif command.lower() == "help":
            print(purple + """
        ╔══════════════════════════════════════════╗
        ║             TORSEARCH - HELP             ║
        ╠══════════════════════════════════════════╣
        ║                                          ║
        ║  search <query>                          ║
        ║    Search for websites on Tor.           ║
        ║                                          ║
        ║  check <url>                             ║
        ║    Check if a website is online.         ║
        ║                                          ║
        ║  GENERAL COMMANDS                        ║
        ║                                          ║
        ║  clear                                   ║
        ║    Clear the terminal.                   ║
        ║                                          ║
        ║  help                                    ║
        ║    Display this help menu.               ║
        ║                                          ║
        ║  exit                                    ║
        ║    Exit TorSearch.                       ║
        ║                                          ║
        ╠══════════════════════════════════════════╣
        ║  EXAMPLES                                ║
        ║                                          ║
        ║  search cybersecurity                    ║
        ║  check http://example.onion              ║
        ║                                          ║
        ╠══════════════════════════════════════════╣
        ║       TORSEARCH | github.com/Eltotiz     ║
        ╚══════════════════════════════════════════╝
""")
        elif command.lower() == "exit":
            print()
            print("\nExiting...")
            break

        else:
            print(
                Fore.RED + "   [-] " +
                Fore.WHITE + f"Invalid command '{command}'. Use help for a list of commands."
            )

    except KeyboardInterrupt:
        print()
        print("\nExiting...")
        break

    except EOFError:
        break
