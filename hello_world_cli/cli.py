import argparse
import sys
from . import __version__

def main():
    parser = argparse.ArgumentParser(description='Print Hello, World! in various languages.')
    parser.add_argument('--lang', '-l', default='en', help='Language code (default: en)')
    parser.add_argument('--list-languages', action='store_true', help='List available languages')
    parser.add_argument('--version', action='version', version=f'%(prog)s {__version__}')

    args = parser.parse_args()

    if args.list_languages:
        print("Available languages:")
        for code, name in LANGUAGES.items():
            print(f"  {code}: {name}")
        return

    greeting = LANGUAGES.get(args.lang)
    if greeting is None:
        print(f"Error: Language '{args.lang}' not supported.", file=sys.stderr)
        sys.exit(1)

    print(greeting)

# Dictionary of language codes to greetings
LANGUAGES = {
    'en': 'Hello, World!',
    'es': '¡Hola, Mundo!',
    'fr': 'Bonjour le monde !',
    'de': 'Hallo, Welt!',
    'it': 'Ciao, Mondo!',
    'pt': 'Olá, Mundo!',
    'ru': 'Привет, мир!',
    'zh': '你好，世界！',
    'ja': 'こんにちは世界！',
    'ko': '안녕하세요, 세계!',
}

if __name__ == '__main__':
    main()