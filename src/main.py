from harmonizer import Harmonizer
from tonation import Tonation
from chord import Chord

import msvcrt

if __name__ == '__main__':
    # harmonizer:Harmonizer = Harmonizer(Tonation('C', 'maj'))
    # melody:list[str] = ['C', 'B', 'D', 'C', 'A', 'G', 'A', 'C', 'B', 'D', 'C', 'C']

    # harmonized:list[Chord] = harmonizer.harmonize(melody)

    # for n, ch in zip(melody, harmonized):
    #     print(f"{n}: {str(ch)}")

    character:str = msvcrt.getch().decode("utf-8")
    harmonizer:Harmonizer = Harmonizer(Tonation('C', 'maj'))

    while character != "X":
        print(character, harmonizer.chordify(character))
        character = msvcrt.getch().decode("utf-8")

