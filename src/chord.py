from utils import BASE_NOTES, MODES
from tonation import Tonation

class Chord:
    def __init__(self, name:str, mode:str):
        if name[0] not in BASE_NOTES:
            raise ValueError('Invalid name')
        
        if mode not in MODES:
            raise ValueError('Invalid mode')

        self.name:str = name
        self.mode:str = mode
        self.function:(str | None) = None
        self.notes:list[str] = []

        self.__create_notes()

    def make_flat(self, note:str) -> str:
        if note[-1] == '#':
            return note[:-1]
        else:
            return note + "b"

    def make_sharp(self, note:str) -> str:
        if note[-1] == 'b':
            return note[:-1]
        else:
            return note + "#"

    def __create_notes(self) -> None:
        if self.mode in ['maj', 'min']:
            tmp:Tonation = Tonation(self.name, self.mode)
            self.notes = [tmp[0], tmp[2], tmp[4]]
        elif self.mode == 'dim':
            tmp:Tonation = Tonation(self.name, 'min')
            self.notes = [tmp[0], tmp[2], self.make_flat(tmp[4])]
        else:
            tmp:Tonation = Tonation(self.name, 'maj')
            self.notes = [tmp[0], tmp[2], self.make_sharp(tmp[4])]

    def __eq__(self, other):
        if hasattr(other, 'notes'):
            return self.notes == other.notes
        
        return False

    def __str__(self) -> str:
        return f'{self.name} {self.mode}'
    
    def __repr__(self) -> str:    
        display_name:str = f'{self.name} {self.mode}'
        display_notes:str = '['

        for n in self.notes:
            display_notes += f'{n}, '

        display_notes = display_notes.removesuffix(', ')
        display_notes += ']'

        return f"{display_name} {display_notes}"

