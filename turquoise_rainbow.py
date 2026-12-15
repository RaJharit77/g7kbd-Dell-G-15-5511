from g7kbd import AWELC, find_device, MODE_MORPH

# Rainbow avec ton bleu turquoise préféré
PALETTE = [
    0xFF0000,  # Rouge
    0xFFA500,  # Orange
    0xFFFF00,  # Jaune
    0x008000,  # Vert
    0x40E0D0,  # Bleu turquoise
    0x0000FF,  # Bleu
    0x800080,  # Violet
]

PERIOD_MS = 1800
TEMPO = 0xFA

# False = test temporaire
# True = enregistrement permanent dans le contrôleur
SAVE = True

device = find_device()

if not device:
    raise SystemExit("Contrôleur Alienware introuvable.")

with AWELC(device) as dev:
    zone_actions = {}

    for zone in range(dev.zone_count()):
        shift = zone % len(PALETTE)

        # Décaler les couleurs pour créer un effet Rainbow Wave
        colors = PALETTE[-shift:] + PALETTE[:-shift] if shift else PALETTE

        zone_actions[zone] = [
            (MODE_MORPH, PERIOD_MS, TEMPO, color)
            for color in colors
        ]

    dev.apply(zone_actions, save=SAVE)

    print(f"Rainbow turquoise appliqué à {dev.zone_count()} zones.")
    print("Mode permanent :", SAVE)
