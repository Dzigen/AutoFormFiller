from dataclasses import dataclass, field

@dataclass
class DialogueParserConfig:
    agent_driver_config: AgentDriverConfig = field()

class DialogueParser:


    def __init__(self, config: DialogueParserConfig):
        pass