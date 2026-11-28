import re
import sys
import requests


def download_url_and_get_all_hrefs(url):
    """
    Funkce stahne url predanou v parametru url pomoci volani response = requests.get(),
    zkontroluje navratovy kod response.status_code, ktery musi byt 200,
    pokud ano, najdete ve stazenem obsahu stranky response.content vsechny vyskyty
    <a href="url">odkaz</a> a z nich nactete url, ktere vratite jako seznam pomoci return
    """
    hrefs = []

    response = requests.get(url)
    if response.status_code != 200:
        raise Exception(f"Stazeni se nezdarilo, navratovy kod: {response.status_code}")

    # najdi vsechny <a href="url">odkaz</a> a vytahni z nich url
    vzor = r'<a\s(?:[^>]*?\s)?href=(["\'])(.*?)\1'
    for nalez in re.finditer(vzor, response.text, re.IGNORECASE):
        hrefs.append(nalez.group(2))

    return hrefs


if __name__ == "__main__":
    try:
        url = sys.argv[1]
        hrefs = download_url_and_get_all_hrefs(url)
        for href in hrefs:
            print(href)
    # osetrete potencialni chyby pomoci vetve except
    except requests.exceptions.RequestException as e:
        print(f"Chyba pri stahovani stranky: {e}")
    except Exception as e:
        print(f"Program skoncil chybou: {e}")
