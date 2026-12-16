import time
import random

# Автомат Мура
class MooreMachine:
    def __init__(self):
        self.state = 'S0'

        self.outputs = {
            'S0': 'R',
            'S1': 'Y',
            'S2': 'G_blink',
            'S3': 'G'
        }

        self.transitions = {
            ('S0', 'T'): 'S1', ('S0', 'B'): 'S2',
            ('S1', 'T'): 'S3', ('S1', 'B'): 'S2',
            ('S2', 'T'): 'S3', ('S2', 'B'): 'S2',
            ('S3', 'T'): 'S0', ('S3', 'B'): 'S3',
        }

    def step(self, event):
        self.state = self.transitions[(self.state, event)]

    def get_output(self):
        return self.outputs[self.state]


# Автомат Мили
class MealyMachine:
    def __init__(self):
        self.state = 'S0'
        
        self.transitions = {
            ('S0', 'T'): ('S1', 'Y'),
            ('S0', 'B'): ('S2', 'G_blink'),
            ('S1', 'T'): ('S2', 'G'),
            ('S1', 'B'): ('S2', 'G_blink'),
            ('S2', 'T'): ('S0', 'R'),
            ('S2', 'B'): ('S2', 'G'),
        }

    def process(self, event):
        self.state, action = self.transitions[(self.state, event)]
        return action


# Сравнение
if __name__ == "__main__":

    events = [random.choice(['T', 'B']) for _ in range(10_000)]

    moore = MooreMachine()
    mealy = MealyMachine()

    # Замер времени для Мура
    start_moore = time.perf_counter()
    for e in events:
        moore.step(e)
        _ = moore.get_output()
    time_moore = time.perf_counter() - start_moore

    # Замер времени для Мили
    start_mealy = time.perf_counter()
    for e in events:
        _ = mealy.process(e)
    time_mealy = time.perf_counter() - start_mealy

    print(f"Время работы автомата Мура: {time_moore:.6f} сек.")
    print(f"Время работы автомата Мили: {time_mealy:.6f} сек.")


class TuringMachine:
    def __init__(self, tape_str):
        self.tape = list(tape_str) + ['_']
        self.head = 0
        self.state = 'q_RED'  # Начальное состояние (горит Красный)

        self.rules = {
            # Из состояния Красный (q_RED)
            ('q_RED', 'T'): ('Y', 'R', 'q_YELLOW'),
            ('q_RED', 'B'): ('M', 'R', 'q_BLINK'),
            ('q_RED', '_'): ('_', 'N', 'HALT'),

            # Из состояния Желтый (q_YELLOW)
            ('q_YELLOW', 'T'): ('G', 'R', 'q_GREEN'),
            ('q_YELLOW', 'B'): ('M', 'R', 'q_BLINK'),
            ('q_YELLOW', '_'): ('_', 'N', 'HALT'),

            # Из состояния Мигающий зеленый (q_BLINK)
            ('q_BLINK', 'T'): ('G', 'R', 'q_GREEN'),
            ('q_BLINK', 'B'): ('M', 'R', 'q_BLINK'),
            ('q_BLINK', '_'): ('_', 'N', 'HALT'),

            # Из состояния Зеленый (q_GREEN)
            ('q_GREEN', 'T'): ('R', 'R', 'q_RED'),
            ('q_GREEN', 'B'): ('G', 'R', 'q_GREEN'),
            ('q_GREEN', '_'): ('_', 'N', 'HALT'),
        }

    def run(self):
        print(f"Начальная лента: {''.join(self.tape)}")
        while self.state != 'HALT':
            symbol = self.tape[self.head]
            new_symbol, direction, new_state = self.rules[(self.state, symbol)]
            
            self.tape[self.head] = new_symbol
            self.state = new_state
            
            if direction == 'R':
                self.head += 1
            elif direction == 'L':
                self.head -= 1

        print(f"Итоговая лента:  {''.join(self.tape)}")


if __name__ == "__main__":
    tm = TuringMachine("TBTT")
    tm.run()


