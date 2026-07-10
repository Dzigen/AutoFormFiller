from __future__ import annotations
from dataclasses import dataclass, field
from typing import List, Dict, Optional

@dataclass
class QuestionSection:
    main_utterance_idx: int
    start_utterance_idx: int
    end_utterance_idx: int

    extracted_information: Optional[str] = None

@dataclass
class TopicSection:
    title: str

    main_utterance_idx: int
    start_utterance_idx: int
    end_utterance_idx: int

    main_question: Optional[QuestionSection] = None

    sub_sections: Dict[str, TopicSection]  = field(default_factory=lambda: dict())
    sub_sections_chronology: List[str] = field(default_factory=lambda: list())

@dataclass
class TopicsTree:

    sub_sections: Dict[str, TopicSection] = field(default_factory=lambda: dict())
    sub_sections_chronology: List[str] = field(default_factory=lambda: list())

    section_cursor: List[str] = field(default_factory=lambda: ['root'])

    def add_topic_section(self, topic_section: TopicSection) -> str:
        # TODO
        pass

    def add_question_info(self, question_info: QuestionSection) -> None:
        # TODO
        pass

    def update_related_sections_boundaries(self) -> None:
        # TODO
        pass

    def get_related_sections_titles(self) -> List[str]:
        # TODO
        pass
        
    def move_cursor_on_parent_section(self) -> None:
        # TODO
        pass

    def move_cursor_on_child_section(self, tsid: str) -> None:
        # TODO
        pass