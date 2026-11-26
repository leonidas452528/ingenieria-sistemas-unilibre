
def generate_ascii_art(text):
    """Generates ASCII art for the given text."""
    font = {
        'L': [
            "L       ",
            "L       ",
            "L       ",
            "L       ",
            "LLLLLLL "
        ],
        'E': [
            "EEEEEEE ",
            "E       ",
            "EEEEEEE ",
            "E       ",
            "EEEEEEE "
        ],
        'O': [
            " OOOOO  ",
            "O     O ",
            "O     O ",
            "O     O ",
            " OOOOO  "
        ],
        'N': [
            "N     N ",
            "NN    N ",
            "N N   N ",
            "N  N  N ",
            "N   NNN "
        ],
        'I': [
            "IIIIIII ",
            "   I    ",
            "   I    ",
            "   I    ",
            "IIIIIII "
        ],
        'D': [
            "DDDDDD  ",
            "D     D ",
            "D     D ",
            "D     D ",
            "DDDDDD  "
        ],
        'A': [
            "   A    ",
            "  A A   ",
            " AAAAA  ",
            "A     A ",
            "A     A "
        ],
        'S': [
            " SSSSSS ",
            "S       ",
            " SSSSSS ",
            "      S ",
            "SSSSSS  "
        ]
    }

    output = [""] * 5
    for char in text:
        if char.upper() in font:
            for i in range(5):
                output[i] += font[char.upper()][i]

    for line in output:
        print(line)

if __name__ == "__main__":
    generate_ascii_art("LEONIDAS")
