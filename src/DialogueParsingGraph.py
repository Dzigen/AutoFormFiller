from dataclasses import field
from typing import List, Dict, TypedDict
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langchain_core.runnables import RunnableConfig

from .utils import DialogueRole, UtteranceLabel, DialogueStateTracker
from .TopicsTree import TopicsTree, QuestionSection

class DialogueState(TypedDict):
    dialogue_session: List[Dict[DialogueRole, str]]
    
    state_tracker: DialogueStateTracker = field(default_factory=lambda: DialogueStateTracker())
    topics_tree: TopicsTree = field(default_factory=lambda: TopicsTree())

    current_utterance_idx: int = 0
    tmp_question_info: QuestionSection = field(default_factory=lambda: QuestionSection())

    dialogue_labels: List[UtteranceLabel] = field(default_factory=lambda: list())


def autoincrement_current_utternace_idx(state: DialogueState):
    return {'current_utterance_idx': state['current_utterance_idx'] + 1}

def select_state_handler(state: DialogueState):
    if state['current_utterance_idx'] >= len(state['dialogue_session']):
        if state['state_tracker'].state == "answering main question (by client)":
            return 'last_question_section_handler'
        else:
            return 'end'
    else:
        return state['state_tracker'].state 

def start_dialogue_handler(state: DialogueState, config: RunnableConfig):
    
    curr_idx = state["current_utterance_idx"]
    state_tracker = state["state_tracker"]

    if state["dialogue_session"][curr_idx]['role'] is not DialogueRole.MANAGER:
        state_tracker.unknown_action()
        return {'state_tracker': state_tracker}
    
    llm_connector = config['llm']

def topic_defining_handler(state: DialogueState, config: RunnableConfig):
    pass

def main_asking_handler(state: DialogueState, config: RunnableConfig):
    pass

def clarifying_by_client_handler(state: DialogueState, config: RunnableConfig):
    pass

def client_informing_handler(state: DialogueState, config: RunnableConfig):
    pass

def clarifying_by_manager_handler(state: DialogueState, config: RunnableConfig):
    pass

def answering_main_handler(state: DialogueState, config: RunnableConfig):
    pass

def last_question_section_handler(state: DialogueState, config: RunnableConfig):
    pass

DIALOGUE_PARSING_GRAPH = StateGraph(DialogueState)
DIALOGUE_PARSING_GRAPH.add_node("next_utterancce", autoincrement_current_utternace_idx)
DIALOGUE_PARSING_GRAPH.add_edge(START, "next_utterancce")

DIALOGUE_PARSING_GRAPH.add_node("start_dialogue_handler", start_dialogue_handler)
DIALOGUE_PARSING_GRAPH.add_edge("start_dialogue_handler", "next_utterancce")

DIALOGUE_PARSING_GRAPH.add_node("topic_defining_handler", topic_defining_handler)
DIALOGUE_PARSING_GRAPH.add_edge("topic_defining_handler", "next_utterancce")

DIALOGUE_PARSING_GRAPH.add_node("main_asking_handler", main_asking_handler)
DIALOGUE_PARSING_GRAPH.add_edge("main_asking_handler", "next_utterancce")

DIALOGUE_PARSING_GRAPH.add_node("clarifying_by_client_handler", clarifying_by_client_handler)
DIALOGUE_PARSING_GRAPH.add_edge("clarifying_by_client_handler", "next_utterancce")

DIALOGUE_PARSING_GRAPH.add_node("client_informing_handler", client_informing_handler)
DIALOGUE_PARSING_GRAPH.add_edge("client_informing_handler", "next_utterancce")

DIALOGUE_PARSING_GRAPH.add_node("clarifying_by_manager_handler", clarifying_by_manager_handler)
DIALOGUE_PARSING_GRAPH.add_edge("clarifying_by_manager_handler", "next_utterancce")

DIALOGUE_PARSING_GRAPH.add_node("answering_main_handler", answering_main_handler)
DIALOGUE_PARSING_GRAPH.add_edge("answering_main_handler", "next_utterancce")

DIALOGUE_PARSING_GRAPH.add_node("last_question_section_handler", last_question_section_handler)
DIALOGUE_PARSING_GRAPH.add_edge("last_question_section_handler", END)

DIALOGUE_PARSING_GRAPH.add_conditional_edges(
    "next_utterancce", 
    select_state_handler, 
    {
        'start': 'start_dialogue_handler', 
        'explicit topic definition (by manager)': 'topic_defining_handler', 
        'asking main question (by manager)': 'main_asking_handler', 
        'asking clarifying question (by client)': 'clarifying_by_client_handler', 
        'informing client (by manager)': 'client_informing_handler', 
        'asking clarifying question (by manager)': 'clarifying_by_manager_handler', 
        'answering main question (by client)': 'answering_main_handler',
        'handling_last_question_section': 'last_question_section_handler',
        'end': END
    }
)