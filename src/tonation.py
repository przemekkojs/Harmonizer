from utils import BASE_NOTES, SHARPS_QUEUE, FLATS_QUEUE

class Tonation:
    def __init__(self, name:str, mode:str):
        if name[0] not in BASE_NOTES:
            raise ValueError('Invalid name')
        
        if mode not in ['maj', 'min']:
            raise ValueError('Invalid mode')

        self.name:str = name
        self.mode:str = mode
        self.n_sharps:int = 0
        self.n_flats:int = 0
        self.notes:list[str] = []

        self.__calculate_accidentals()
        self.__create_notes()

    def __calculate_accidentals(self) -> None:
        queue_maj_sharps:list[str] = ['C', 'G', 'D', 'A', 'E', 'B', 'F#', 'C#']
        queue_maj_flats:list[str] = ['C', 'F', 'Bb', 'Eb', 'Ab', 'Db', 'Gb', 'Cb']

        try:
            self.n_sharps = queue_maj_sharps.index(self.name)
        except ValueError:
            try:
                self.n_flats = queue_maj_flats.index(self.name)
            except ValueError:
                pass

        if self.mode == 'min':
            self.n_sharps -= 3
            self.n_flats += 3

            if self.n_sharps > 0:
                self.n_flats = 0
            else:
                if self.n_sharps > -3:
                    self.n_flats = abs(self.n_sharps)

                self.n_sharps = 0


    def __create_notes(self) -> None:
        tmp = list(BASE_NOTES)

        for i in range(self.n_sharps):
            tmp[SHARPS_QUEUE[i]] += '#'
        
        for i in range(self.n_flats):
            tmp[FLATS_QUEUE[i]] += 'b'
            
        self.notes = [tmp[index % len(tmp)] for index in range(tmp.index(self.name[0]), tmp.index(self.name[0]) + 7)]

    def __getitem__(self, index:int) -> str:
        return self.notes[index]
    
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

