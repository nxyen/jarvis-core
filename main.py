from commands import commands

if __name__ == "__main__":
    print("Jarvis online")
    while True:
        user_input = input("jarvis> ").strip()

        if not user_input:
            continue
        parts = user_input.split(maxsplit=1)

        if len(parts) == 2:
            rest = parts[1]
        else:
            rest = ''

        command = parts[0].lower()
        if command == 'quit':
            print('Jarvis says goodbye sir.')
            break
        elif command in commands:
            com = commands[command]
            com(rest)
        else:
            print("Don't know that one yet sir. Type help.")
