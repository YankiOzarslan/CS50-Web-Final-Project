import sys
import pyfiglet

def main():
    if len(sys.argv) == 1:
        font = "standard"
    elif len(sys.argv) == 3 and sys.argv[1] in ["-f", "--font"]:
        font = sys.argv[2]
    else:
        sys.exit("Invalid usage")

    try:
        text = input("Input: ")
        f = pyfiglet.Figlet(font=font)
        print(f.renderText(text))
    except pyfiglet.FontNotFound:
        sys.exit("Invalid font")

main()
