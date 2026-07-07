from chord import Chord
from tonation import Tonation
from utils import MAJ_TONATION_QUEUE, MIN_TONATION_QUEUE, FUNCTIONS_QUEUE

from random import choice

class Harmonizer:
    def __init__(self, tonation:Tonation):
        self.tonation:Tonation = tonation
        self.chords:list[Chord] = []
        self.history:list[Chord] = []

        for note, mode in zip(tonation.notes, MAJ_TONATION_QUEUE if tonation.mode == 'maj' else MIN_TONATION_QUEUE):
            to_append:Chord = Chord(note, mode)
            to_append.function = FUNCTIONS_QUEUE[tonation.notes.index(note)]
            self.chords.append(to_append)

    def matching_chords(self, note:str) -> list[Chord]:
        result:list[Chord] = []

        for chord in self.chords:
            if note in chord.notes:
                result.append(chord)

        return result
    
    def get_best_suited_chord(self, pool:list[Chord]) -> Chord:
        last_chord:(Chord | None) = self.history[-1] if len(self.history) > 0 else None

        if last_chord is None:
            return choice(pool)
        else:
            if (len(pool) == 1):
                return pool[0]

            to_check:Chord = pool[-1]

            if last_chord == to_check:
                return self.get_best_suited_chord(pool[:-1])
            else:
                return choice(pool)

    def chordify(self, note:str) -> Chord:
        matching:Chord = self.matching_chords(note)
        winner:Chord = self.get_best_suited_chord(matching)
        self.history.append(winner)
        
        return winner

    def harmonize(self, melody:list[str]) -> list[Chord]:
        return [self.chordify(note) for note in melody]

