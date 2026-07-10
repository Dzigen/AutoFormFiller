from typing import List
from transitions.extensions import GraphMachine

class DialogueStateTracker(object):
    
    states: List[str] = [
        'start', 
        'explicit topic definition (by manager)', 
        'asking main question (by manager)', 
        'asking clarifying question (by client)', 
        'informing client (by manager)', 
        'asking clarifying question (by manager)', 
        'answering main question (by client)',
        'end']

    def __init__(self):
        self.machine = GraphMachine(model=self, states=DialogueStateTracker.states, initial="start", title="Dialogue (Manager-Client) Graph", show_conditions=True)

        # 'start' state directions
        self.machine.add_transition(trigger='declare_topic', source='start', dest='explicit topic definition (by manager)')
        self.machine.add_transition(trigger='ask_client', source='start', dest='asking main question (by manager)')
        self.machine.add_transition(trigger='unknown_action', source='start', dest='start')
        self.machine.add_transition(trigger='end_dialogue', source='start', dest='end')
        
        # 'explicit topic definition (by manager)' state directions
        self.machine.add_transition(trigger='ask_client', source='explicit topic definition (by manager)', dest='asking main question (by manager)')
        self.machine.add_transition(trigger='unknown_action', source='explicit topic definition (by manager)', dest='explicit topic definition (by manager)')
        self.machine.add_transition(trigger='declare_topic', source='explicit topic definition (by manager)', dest='explicit topic definition (by manager)')
        self.machine.add_transition(trigger='end_dialogue', source='explicit topic definition (by manager)', dest='end')
        
        # 'asking main question (by manager)' state directions
        self.machine.add_transition(trigger='clarify_manager_question', source='asking main question (by manager)', dest='asking clarifying question (by client)')
        self.machine.add_transition(trigger='answer_question', source='asking main question (by manager)', dest='answering main question (by client)')
        self.machine.add_transition(trigger='unknown_action', source='asking main question (by manager)', dest='asking main question (by manager)')
        self.machine.add_transition(trigger='end_dialogue', source='asking main question (by manager)', dest='end')

        # 'asking clarifying question (by client)' state directions
        self.machine.add_transition(trigger='inform_client', source='asking clarifying question (by client)', dest='informing client (by manager)')
        self.machine.add_transition(trigger='unknown_action', source='asking clarifying question (by client)', dest='asking clarifying question (by client)')
        self.machine.add_transition(trigger='end_dialogue', source='asking clarifying question (by client)', dest='end')
        
        # 'informing client (by manager)' state directions
        self.machine.add_transition(trigger='answer_question', source='informing client (by manager)', dest='answering main question (by client)')
        self.machine.add_transition(trigger='clarify_manager_question', source='informing client (by manager)', dest='asking clarifying question (by client)')
        self.machine.add_transition(trigger='unknown_action', source='informing client (by manager)', dest='informing client (by manager)')
        self.machine.add_transition(trigger='end_dialogue', source='informing client (by manager)', dest='end')
        
        # 'asking clarifying question (by manager)' state directions
        self.machine.add_transition(trigger='answer_question', source='asking clarifying question (by manager)', dest='answering main question (by client)')
        self.machine.add_transition(trigger='clarify_manager_question', source='asking clarifying question (by manager)', dest='asking clarifying question (by client)')
        self.machine.add_transition(trigger='unknown_action', source='asking clarifying question (by manager)', dest='asking clarifying question (by manager)')
        self.machine.add_transition(trigger='end_dialogue', source='asking clarifying question (by manager)', dest='end')

        # 'answering main question (by client)' state directions
        self.machine.add_transition(trigger='clarify_client_answer', source='answering main question (by client)', dest='asking clarifying question (by manager)')
        self.machine.add_transition(trigger='declare_topic', source='answering main question (by client)', dest='explicit topic definition (by manager)')
        self.machine.add_transition(trigger='ask_client', source='answering main question (by client)', dest='asking main question (by manager)')
        self.machine.add_transition(trigger='unknown_action', source='answering main question (by client)', dest='answering main question (by client)')
        self.machine.add_transition(trigger='end_dialogue', source='answering main question (by client)', dest='end')


if __name__ == "__main__":
    dp_machine = DialogueStateTracker()
    dp_machine.get_graph().draw('dialogue_parser_sm_graph.png', prog='dot') #, args='-Gdpi=300')