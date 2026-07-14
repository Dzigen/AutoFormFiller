from dataclasses import dataclass, field
from typing import Dict, List, Union
from langgraph.graph.state import CompiledStateGraph, StateGraph

from .agents import AgentDriverConfig
from .utils.data_structs import DialogueSession, FormQA
from .TopicsTree import TopicsTree
from .DialogueParsingGraph import DIALOGUE_PARSING_GRAPH

@dataclass
class InformationExtractorConfig:
    agent_driver_config: AgentDriverConfig = field(default_factory=lambda: AgentDriverConfig())
    pai_config: PersonalAIConfig = field(default_factory=)



class InformationExtractorV2:
    # стадии:
    # 1. структурировать диалог
    # 2. суммаризировать независимые фрагменты информации
    # 3. сохранить фрагменты текста в PAI
    # 4. воспользоваться сгенерированными вопросами для получения информации по полям формы
    # 5. собрать всё в json


    def __init__(self, config: InformationExtractorConfig):
        self.config = config
        self.dialogue_parser: CompiledStateGraph = DIALOGUE_PARSING_GRAPH.compile()
        self.dialogue_topics_tree: Union[None, TopicsTree] = None
        self.form_qa: FormQA = ...

        self.initiate_personalai(self.config.pai_config)

    def initiate_personalai(self, pai_config: PersonalAIConfig) -> None:
        # TODO
        pass

    def extract_client_answers(self, dialogue_session: DialogueSession) -> List[str]:
        # TODO
        pass

    def store_information_in_memory(self, texts: List[str]) -> None:
        for text in texts:
            self.personalai.update_memory(text)

    def get_answers_from_memory(self) -> None:
        for field_qa in self.form_qa.fields_qa:
            answer, _, _ = self.personalai.answer_question(field_qa.question)
            field_qa.answer = answer

    def extract(self, dialogue_session: DialogueSession) -> Dict[str, str]:
        
        client_answers: List[str] = self.extract_client_answers(dialogue_session)
        self.store_information_in_memory(client_answers)
        self.get_answers_from_memory()

        # TODO
        # return /