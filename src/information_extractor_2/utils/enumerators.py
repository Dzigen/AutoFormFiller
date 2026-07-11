from enum import Enum

class UtteranceLabel(Enum):
    MANAGER_EXPLICIT_TOPIC=1
    MANAGER_ASK=2
    MANAGER_INFORM=3
    MANAGER_CLARIFY=4

    CLIENT_CLARIFY=5
    CLIENT_ANSWER=6

class DialogueRole(Enum):
    MANAGER='Manager'
    CLIENT='Client'

