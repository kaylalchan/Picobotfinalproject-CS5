# Names: Raajal Achlawat and Kayla Chan
# Project: Picobot genetic algorithm - milestone (Program + World simulator)
# Date: December 7, 2026

import random

# Global constants
HEIGHT = 25
WIDTH = 25
NUMSTATES = 5
STATES = list(range(NUMSTATES))
POSSIBLE_SURROUNDINGS = ['xxxx', 'Nxxx', 'NExx', 'NxWx', 'xxxS',
                         'xExS', 'xxWS', 'xExx', 'xxWx']
MOVES = ['N', 'E', 'W', 'S']
WALL = '+'
VISITED = 'o'
EMPTY = ' '
PICOBOT = 'P'


class Program:
    def __init__(self):
        self.rules = {}

    def __repr__(self):
        """Returns the program as text that can be pasted into the
        Picobot simulator."""
        lines = []
        for key in sorted(self.rules.keys()):
            move, new_state = self.rules[key]
            lines.append(f'{key[0]} {key[1]} -> {move} {new_state}')
        return '\n'.join(lines)

    def randomize(self):
        """Makes a random rule for every (state, surroundings) pair,
        never moving into a wall."""
        for state in STATES:
            for pattern in POSSIBLE_SURROUNDINGS:
                legal = [m for m in MOVES if m not in pattern]
                self.rules[(state, pattern)] = (random.choice(legal),
                                                random.choice(STATES))

    def getMove(self, state, surroundings):
        """Returns the (move, new state) tuple for this situation."""
        return self.rules[(state, surroundings)]

    def working(self):
        """Sets self to a known room-clearing program (for testing)."""
        for st in STATES:
            for surr in POSSIBLE_SURROUNDINGS:
                if st == 0 and ('N' not in surr):   val = ('N', 0)
                elif st == 0 and ('W' in surr):     val = ('E', 2)
                elif st == 0:                       val = ('W', 1)
                elif st == 1 and ('S' not in surr): val = ('S', 1)
                elif st == 1 and ('W' in surr):     val = ('E', 2)
                elif st == 1:                       val = ('W', 0)
                elif st == 2 and ('E' not in surr): val = ('E', 2)
                elif st == 2 and ('N' in surr):     val = ('S', 1)
                elif st == 2:                       val = ('N', 0)
                else:
                    stepdir = surr[0]
                    while stepdir in surr:
                        stepdir = random.choice(MOVES)
                    val = (stepdir, st)
                self.rules[(st, surr)] = val

    # Lets sorted() work on (fitness, program) pairs later
    def __gt__(self, other):
        return random.choice([True, False])

    def __lt__(self, other):
        return random.choice([True, False])


class World:
    def __init__(self, initial_row, initial_col, program):
        self.row = initial_row
        self.col = initial_col
        self.state = 0
        self.program = program
        self.room = [[EMPTY] * WIDTH for row in range(HEIGHT)]
        # outer walls
        for col in range(WIDTH):
            self.room[0][col] = WALL
            self.room[HEIGHT - 1][col] = WALL
        for row in range(HEIGHT):
            self.room[row][0] = WALL
            self.room[row][WIDTH - 1] = WALL
        # Picobot
        self.room[self.row][self.col] = PICOBOT

    def __repr__(self):
        return '\n'.join(''.join(row) for row in self.room)

    def getCurrentSurroundings(self):
        """Returns a string like 'xExx' (order: N, E, W, S)."""
        result = ''
        result += 'N' if self.room[self.row - 1][self.col] == WALL else 'x'
        result += 'E' if self.room[self.row][self.col + 1] == WALL else 'x'
        result += 'W' if self.room[self.row][self.col - 1] == WALL else 'x'
        result += 'S' if self.room[self.row + 1][self.col] == WALL else 'x'
        return result

    def step(self):
        """Moves Picobot one step according to its program."""
        surroundings = self.getCurrentSurroundings()
        move, new_state = self.program.getMove(self.state, surroundings)

        self.room[self.row][self.col] = VISITED   # mark old spot

        if move == 'N':
            self.row -= 1
        elif move == 'S':
            self.row += 1
        elif move == 'E':
            self.col += 1
        elif move == 'W':
            self.col -= 1

        self.state = new_state
        self.room[self.row][self.col] = PICOBOT

    def run(self, steps):
        for i in range(steps):
            self.step()

    def fractionVisitedCells(self):
        """Fraction of the interior cells Picobot has touched."""
        visited = 0
        for row in self.room:
            for cell in row:
                if cell == VISITED or cell == PICOBOT:
                    visited += 1
        return visited / ((HEIGHT - 2) * (WIDTH - 2))


# ---- quick tests ----
if __name__ == '__main__':
    p = Program()
    p.randomize()
    print(p)                      # should print 45 rules
    print(len(p.rules))           # 45

    start_row = random.randint(1, HEIGHT - 2)
    start_col = random.randint(1, WIDTH - 2)

    w = World(start_row, start_col, p)
    print(w)
    w.run(1000)
    print(w)
    print('Random program fraction visited:', w.fractionVisitedCells())

    good = Program()
    good.working()
    w2 = World(start_row, start_col, good)
    w2.run(1000)
    print(w2)
    print('Working program fraction visited:', w2.fractionVisitedCells())  # ~1.0
