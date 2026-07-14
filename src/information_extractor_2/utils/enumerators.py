from enum import Enum

class UtteranceLabel(Enum):
    OPERATOR_EXPLICIT_TOPIC=1
    OPERATOR_ASK=2
    OPERATOR_INFORM=3
    OPERATOR_CLARIFY=4

    CLIENT_CLARIFY=5
    CLIENT_ANSWER=6

class DialogueRole(Enum):
    OPERATOR='Operator'
    CLIENT='Client'

