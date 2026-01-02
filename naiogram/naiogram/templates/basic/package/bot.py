import os

TOKEN = os.environ.get('TELEGRAM_TOKEN', 'change-me')

def main():
    print('This is a minimal bot skeleton. TOKEN=', TOKEN)

if __name__ == '__main__':
    main()
