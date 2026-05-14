#!/usr/bin/env python3
"""Interactive ASCII Art Generator — type text, see it big and colorful."""

import sys
import pyfiglet

# ANSI color codes
COLORS = {
    "red":     "\033[91m",
    "green":   "\033[92m",
    "yellow":  "\033[93m",
    "blue":    "\033[94m",
    "magenta": "\033[95m",
    "cyan":    "\033[96m",
    "white":   "\033[97m",
    "rainbow": None,  # special
}
RESET = "\033[0m"
BOLD  = "\033[1m"
CLEAR = "\033[2J\033[H"

RAINBOW_CODES = ["\033[91m", "\033[93m", "\033[92m", "\033[96m", "\033[94m", "\033[95m"]

FONTS = [
    "banner3-D", "big", "block", "bulbhead", "colossal",
    "cosmic",    "doom", "epic",  "isometric1","lean",
    "ogre",      "slant","speed", "standard",  "starwars",
]

def rainbow(text: str) -> str:
    out, i = [], 0
    for ch in text:
        if ch != " ":
            out.append(RAINBOW_CODES[i % len(RAINBOW_CODES)] + ch)
            i += 1
        else:
            out.append(ch)
    return "".join(out) + RESET


def render(text: str, font: str, color: str) -> str:
    try:
        art = pyfiglet.figlet_format(text, font=font)
    except pyfiglet.FontNotFound:
        art = pyfiglet.figlet_format(text, font="standard")

    if color == "rainbow":
        lines = art.splitlines()
        return "\n".join(rainbow(line) for line in lines)
    else:
        return COLORS[color] + art + RESET


def status_bar(font: str, color: str) -> str:
    font_idx = FONTS.index(font) if font in FONTS else 0
    color_names = list(COLORS.keys())
    color_idx  = color_names.index(color) if color in color_names else 0

    fonts_str  = "  ".join(
        (BOLD + f"\033[4m{f}\033[24m" + RESET) if f == font else f
        for f in FONTS
    )
    colors_str = "  ".join(
        (BOLD + f"\033[4m{c}\033[24m" + RESET) if c == color else c
        for c in color_names
    )
    return (
        f"\n{BOLD}FONT :{RESET} {fonts_str}\n"
        f"{BOLD}COLOR:{RESET} {colors_str}\n"
    )


def help_text() -> str:
    return (
        f"\n{BOLD}Commands{RESET}\n"
        "  /font <name>   — change font  (e.g. /font slant)\n"
        "  /color <name>  — change color (e.g. /color cyan)\n"
        "  /fonts         — list all fonts\n"
        "  /colors        — list all colors\n"
        "  /history       — show previously rendered texts\n"
        "  /clear         — clear screen\n"
        "  /quit or Ctrl‑C — exit\n"
        "  anything else  — render as ASCII art\n"
    )


def main():
    font  = "slant"
    color = "cyan"
    history = []

    print(CLEAR, end="")
    print(render("ASCII ART", font, "rainbow"))
    print(help_text())

    while True:
        try:
            bar = status_bar(font, color)
            print(bar)
            line = input(f"{BOLD}>{RESET} ").strip()
        except (EOFError, KeyboardInterrupt):
            print(f"\n{RESET}Bye!")
            sys.exit(0)

        if not line:
            continue

        if line.startswith("/"):
            parts = line.split(maxsplit=1)
            cmd   = parts[0].lower()
            arg   = parts[1].strip() if len(parts) > 1 else ""

            if cmd in ("/quit", "/exit", "/q"):
                print(f"{RESET}Bye!")
                sys.exit(0)

            elif cmd == "/history":
                if history:
                    print("\n".join(f"  {i+1}. {t}" for i, t in enumerate(history)) + "\n")
                else:
                    print("No history yet.\n")

            elif cmd == "/clear":
                print(CLEAR, end="")

            elif cmd == "/fonts":
                print("\n".join(f"  {f}" for f in FONTS) + "\n")

            elif cmd == "/colors":
                for name, code in COLORS.items():
                    sample = (code or "") + "██" + RESET if code else rainbow("██")
                    print(f"  {sample}  {name}")
                print()

            elif cmd == "/font":
                if arg in FONTS:
                    font = arg
                    print(f"Font → {BOLD}{font}{RESET}\n")
                else:
                    close = [f for f in FONTS if arg.lower() in f.lower()]
                    if close:
                        font = close[0]
                        print(f"Font → {BOLD}{font}{RESET}  (closest match)\n")
                    else:
                        print(f"Unknown font '{arg}'. Try /fonts for the list.\n")

            elif cmd == "/color":
                if arg in COLORS:
                    color = arg
                    print(f"Color → {BOLD}{color}{RESET}\n")
                else:
                    print(f"Unknown color '{arg}'. Try /colors for the list.\n")

            else:
                print(f"Unknown command. {help_text()}")

        else:
            history.append(line)
            print(render(line, font, color))


if __name__ == "__main__":
    main()
