import os
import runpy
import sys


if getattr(sys, "frozen", False):
    base_path = os.path.dirname(os.path.abspath(sys.executable))
    bundled_path = getattr(sys, "_MEIPASS", base_path)
else:
    base_path = os.path.dirname(os.path.abspath(__file__))
    bundled_path = base_path


GAMES = {
    "1": ("Ja/Nein-Generator", "python1.py"),
    "2": ("Tic-Tac-Toe", "tictactoe.py"),
    "3": ("Hangman", "hangman1.py"),
}


def launch_game(name, script):
    candidates = [
        os.path.join(bundled_path, script),
        os.path.join(base_path, script),
    ]
    script_path = next((path for path in candidates if os.path.isfile(path)), None)
    if script_path is None:
        print(f"\n{script} wurde nicht gefunden.")
        print("Lege die Python-Datei neben das Menü oder bundle sie mit dem Menü.")
        input("\nDrücke Enter, um zum Menü zurückzukehren...")
        return

    previous_directory = os.getcwd()
    try:
        if script == "tictactoe.py":
            # PyInstaller cannot detect imports inside a script loaded with runpy.
            import tkinter
            import tkinter.messagebox

        os.chdir(os.path.dirname(script_path))
        runpy.run_path(script_path, run_name="__main__")
    except SystemExit as error:
        if error.code not in (None, 0):
            print(f"\n{name} wurde mit Fehlercode {error.code} beendet.")
    finally:
        os.chdir(previous_directory)

    input("\nDrücke Enter, um zum Menü zurückzukehren...")


def main():
    while True:
        os.system("cls" if os.name == "nt" else "clear")
        print("=" * 40)
        print("      TETRA SCRIPT HUB - MENÜ")
        print("=" * 40)
        for choice, (name, _) in GAMES.items():
            print(f"{choice}) {name}")
        print("4) Beenden")
        print("=" * 40)

        selection = input("Bitte eine Option wählen (1-4): ").strip()
        if selection in GAMES:
            name, script = GAMES[selection]
            launch_game(name, script)
        elif selection == "4":
            print("\nProgramm beendet.")
            break
        else:
            input("\nUngültige Auswahl. Drücke Enter...")


if __name__ == "__main__":
    main()