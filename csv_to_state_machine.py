estados = set()
add_transition_str = ""
funcs_str = ""
params = ""
with open("transitions_state_machine.csv") as file:
    for linha in file.readlines()[1:]:  
        vetor = linha.replace('\n', '').split(',')
        source = vetor[0].replace(' ', '_')
        func = vetor[1].replace(' ', '_')
        if len(vetor[2]) > 0:
            params = vetor[2].split(' ')
        dest = vetor[3].replace(' ', '_')
        add_transition_str += f"\t\tself.machine.add_transition(self.{func}, {source}, {dest})\n\n"
        
        if len(params) > 0:
            funcs_str += f"""\tdef {func}(self, {', '.join(params)}):\n\t\tpass\n\n"""
        else:
            funcs_str += f"""\tdef {func}(self):\n\t\tpass\n\n"""
        estados.add(source)
        estados.add(dest)

msg = f"""{'\n'.join([f'{x} \t\t= "{x}"' for x in estados])}

class Rodada:

    estados = {str(list(estados))}

    def __init__(self, n_jogadores, i_primeiro_jogador=0):

        self.machine = StateMachine(Rodada.estados, INICIO)

{add_transition_str}        
    
{funcs_str}
"""
print(msg)

with open("py sketch.py", 'w') as file:
    file.write(msg)