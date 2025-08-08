# FSM - Finite State Machine
# Filename: FSM.py
# Author: Felipe Wyatt
# Date: 16/07/2025
# Description: Classe de máquina de estados finita personalizada para jogos de carta.
# Copyright: Copyright (c) 2025 Felipe Wyatt
# Version: 1.0.0
# Contact: felipe.wvarga@gmail.com


from types import MethodType

class StateMachine:
    
    def __init__(self, states : list, initial_state : str) -> None:
        self.states = states
        self.current_state = initial_state
        self.last_state = None
        self.transitions = {state : {} for state in self.states} # str : {function : str} => source : {trigger_function : destination}
        self.states_functions = {state : {'on_enter': None, 'on_state': None, 'on_exit' : None} for state in self.states} # state : {'on_enter': function, 'on_state': function, 'on_exit' : function}
        for state in self.states:
            def is_state(self):
                return self.current_state == state
            
            # Adiciona método in_state() para cada estado
            self.__setattr__(f"in_{state.lower()}", MethodType(is_state, self))

    # trocar source e destination por class state, with onEnter and onExit function
    def add_transition(self, trigger_function, source, destination : str):
        # Creates a self method with same name as trigger_function but does the following:
        #   1. if is in a valid state of transition
        #   2.  executes trigger_function
        #   3. checks if transition worked
        #   4. if yes, do exit state call
        #   5. changes to next state
        #   6. do enter state call
        # So when trigger_function is called, executes it and changes state.
        # trigger_function must return a bool, showing that transition is valid.
        # Code example for a wrapped_func that prints the function name:
        #   def greet(self, name):
        #     return f"Hello, {name}!"
        #
        #   obj.add_transition(greet)
        #
        #   print(obj.greet("Alice"))  
        #   # Output:
        #   # Calling function: greet
        #   # Hello, Alice!
        
        if source == '*':
            # from all states
            source = self.states
        
        if type(source) == str:
            if source not in self.states:
                raise ValueError(f"{source} from parameter source is not an existing state.")
            
            if trigger_function in self.transitions[source].keys():
                raise ValueError(f"{trigger_function.__name__} already added as transition for state {source}.")
        

            self.transitions[source][trigger_function] = destination

        elif type(source) == list:
            for _source in source:
                if _source not in self.states:
                    raise ValueError(f"{_source} from parameter source is not an existing state.")
                
            for _source in source:
                self.transitions[_source][trigger_function] = destination

        else:
            raise ValueError("param source must be str or list")
        
         
        
        def wrapped_func(self, *args, **kwargs): 
            # Checks if trigger can be called in current state
            if trigger_function in self.transitions[self.current_state].keys():
                resultado = trigger_function(*args, **kwargs)
                if resultado == None or resultado:
                    self.states_functions[self.current_state]['on_exit'] 
                    _aux = self.transitions[self.current_state][trigger_function]
                    if _aux != self.current_state: # If state changes
                        self.last_state = self.current_state
                        self.current_state = _aux
                    self.states_functions[self.current_state]['on_enter']
                    return True
            return False
        
        # Bind the wrapped function as a method to this instance
        self.__setattr__(trigger_function.__name__, MethodType(wrapped_func, self)) # Wraps function as a class method so self is passed as the first argument
    
    def add_on_enter_function(self, state, enterFunction):
        self.states_functions[state]['on_enter'] = enterFunction
    
    def add_on_state_function(self, state, stateFunction):
        self.states_functions[state]['on_state'] = stateFunction
        
    def add_on_exit_function(self, state, exitFunction):
        self.states_functions[state]['on_exit'] = exitFunction

    def run_state(self):
        self.states_functions[self.current_state]['on_state']

    def valid_transitions(self):
        return [func.__name__ for func in self.transitions[self.current_state].keys()] # [func.__name__ for func in self.transitions.keys() if self.current_state in self.transitions[func]['source']]
    
    def valid_next_states(self):
        return list(self.transitions[self.current_state].values()) #[self.transitions[func]['destination'] for func in self.transitions.keys() if self.current_state in self.transitions[func]['source']]
    
    def transitions_to_str(self):
        msg = "" 
        for source in self.transitions.keys():
            for func in self.transitions[source].keys():
                msg += f"{source} --------{func.__name__}-------> {self.transitions[source][func]}\n" # f"{self.transitions[func]['source']} --------{func.__name__}()--------> {self.transitions[func]['destination']}\n"
        return msg
    
    # def create_diagram(self):
    #     # Create a new directed graph
    #     dot = graphviz.Digraph(format='png')
    #     dot.attr(rankdir='LR')  # Left to Right layout
    #     dot.attr('node', shape='circle')

    #     for state in self.states:
    #         dot.node(state)

    #     # Define transitions
    #     transitions = [
    #         ('Idle', 'Processing', 'start'),
    #         ('Processing', 'Success', 'complete'),
    #         ('Processing', 'Error', 'fail'),
    #         ('Error', 'Idle', 'reset'),
    #         ('Success', 'Idle', 'reset')
    #     ]

    #     # str : {function : str} => source : {trigger_function : destination}
    #     for state in self.states:
    #         source = state
    #         for func in self.transitions[source].keys():
    #             label = func.__name__
    #             destination = self.transitions[source][func]
    #             dot.edge(source, destination, label=label)

    #     # Save to file
    #     output_path = dot.render('state_machine_diagram')
    #     print(f"Diagram saved as: {output_path}")

# Inheriting the class won't work for reusing same method because when add_transition is called, it overwrite the existing self.method
# class Semaforo(StateMachine):
#     e = ['verde', 'amarelo', 'vermelho']

#     def __init__(self):
#         super().__init__(Semaforo.e, Semaforo.e[0])
        
#         self.add_transition(self.roda, Semaforo.e[0], Semaforo.e[1])

#         self.add_transition(self.pula, Semaforo.e[0], Semaforo.e[2])
#         self.add_transition(self.roda, Semaforo.e[1], Semaforo.e[2])
#         self.add_transition(self.roda, Semaforo.e[2], Semaforo.e[0])
    
#     def roda(self):
#         return True
#     def pula(self):
#         return True


if __name__ == "__main__":
    # Code example Seamforo class 2 actions
    class Semaforo(StateMachine):
        e = ['verde', 'amarelo', 'vermelho']

        def __init__(self):
            self.sm = StateMachine(Semaforo.e, Semaforo.e[0])
            
            self.sm.add_transition(self.roda, Semaforo.e[0], Semaforo.e[1])

            self.sm.add_transition(self.pula, Semaforo.e[0], Semaforo.e[2])
            self.sm.add_transition(self.roda, Semaforo.e[1], Semaforo.e[2])
            self.sm.add_transition(self.roda, Semaforo.e[2], Semaforo.e[0])
        
        def roda(self):
            return True
        
        def pula(self):
            return True
        


    sem = Semaforo()   
    print(sem.sm.transitions_to_str())
    print(sem.sm.current_state)
    sem.sm.roda()
    print(sem.sm.current_state)
    sem.sm.pula()
    print(sem.sm.current_state)
    sem.sm.roda()
    print(sem.sm.current_state)
    sem.sm.roda()
        
    # Code example Pontinho with 2 actions
    ESCOLHENDO = 'escolhendo'
    PENSANDO = 'pensando'

    sm = StateMachine([ESCOLHENDO, PENSANDO], PENSANDO)

    def compraCarta() -> bool:
        print("Comprei uma carta!")
        return True

    def descarta(s:str) -> bool:
        if len(s) > 0:
            print("Descartei a carta", s)
            return True
        return False


    sm.add_transition(compraCarta, ESCOLHENDO, PENSANDO)
    sm.add_transition(descarta, PENSANDO, ESCOLHENDO)

    print(sm.transitions_to_str())

    print(sm.current_state)
    sm.descarta("9 copas")
    print(sm.current_state)
    sm.descarta("9 copas")
    print(sm.current_state)
    sm.compraCarta()
    print(sm.current_state)
    print(sm.valid_next_states())
    print(sm.valid_transitions())
