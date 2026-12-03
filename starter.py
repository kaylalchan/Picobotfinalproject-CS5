import random

#Global Constants
states = [0,1,2,3,4]
patterns = ['xxxx', 'Nxxx', 'NExx', 'NxWx', 'xxxS', 'xExS', 'xxWS', 'xExx', 'xxWx']
moves = ['N','E','W','S']

class Program():
    def __init__(self):
        self.rules = {}
    def __repr__(self):
        if not self.rules == {}:
            unsorted_list = list(self.rules.keys())
            sortedkeys = sorted(unsorted_list)
            return_object = ''
            for key in sortedkeys:
                return_object += (f'\n{key[0]} {key[1]} -> {self.rules[key][0]} {self.rules[key][1]}')
            return return_object
    def randomize(self):
        for state in states:
            for pattern in patterns:
                new_rule = []
                while new_rule == []:
                    next_move = random.choice(moves)
                    if not next_move in pattern:
                        new_rule += next_move
                next_state = random.choice(states)
                new_rule.append(next_state)
                tuple_rule = tuple(new_rule)
                self.rules[(state, pattern)] = tuple_rule

b = Program()