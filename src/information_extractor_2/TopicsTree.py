from __future__ import annotations
from dataclasses import dataclass, field
from typing import List, Dict, Optional, Union
from copy import deepcopy, copy

from .utils.data_structs import create_id

def is_interval_valid(low: int, high: int) -> bool:
    if low < 0 or high < 0:
        return False
    if low > high:
        return False
    return True

def is_value_in_interval(value: int, low: int, high: int) -> bool:
    return low <= value <= high

@dataclass
class QuestionSection:
    main_utterance_idx: int
    start_utterance_idx: int
    end_utterance_idx: int

    id: str = field(default_factory=lambda: create_id())

    extracted_information: Optional[str] = None

    def is_section_boundaries_valid(self) -> bool:
        if not is_interval_valid(self.start_utterance_idx, self.end_utterance_idx):
            return False
        if not is_value_in_interval(self.main_utterance_idx, self.start_utterance_idx, self.end_utterance_idx):
            return False
        return True


@dataclass
class TopicSection:
    title: str
    
    main_utterance_idx: int
    start_utterance_idx: int
    end_utterance_idx: int

    id: str = field(default_factory=lambda: create_id())

    main_question: Optional[QuestionSection] = None

    sub_sections: Dict[str, TopicSection]  = field(default_factory=lambda: dict())
    sub_sections_chronology: List[str] = field(default_factory=lambda: list())

    def is_section_boundaries_valid(self) -> bool:
        if not is_interval_valid(self.start_utterance_idx, self.end_utterance_idx):
            return False
        if not is_value_in_interval(self.main_utterance_idx, self.start_utterance_idx, self.end_utterance_idx):
            return False
        return True

    def is_qestion_in_topic_section(self) -> bool:
        t_sidx, t_eidx = self.start_utterance_idx, self.end_utterance_idx
        q_sidx, q_eidx = self.main_question.start_utterance_idx, self.main_question.end_utterance_idx
        
        if not (t_sidx <= q_sidx <= t_eidx):
            return False
        if not (t_sidx <= q_eidx <= t_eidx):
            return False
        return True

    def is_section_boundaries_in_defined_interval(self, min_sidx: int, max_eidx: int) -> bool:
        t_sidx, t_eidx = self.start_utterance_idx, self.end_utterance_idx

        if not (min_sidx <= t_sidx <= max_eidx):
            return False
        if not (min_sidx <= t_eidx <= max_eidx):
            return False
        return True

    def recursive_boundaries_validation(self, min_sidx: Union[None,int] = None, max_eidx: Union[None, int] = None, cursor: Union[None,List[str]] = None) -> None:
        if cursor is None:
            cursor = [self.id]
        if min_sidx is None:
            min_sidx = self.start_utterance_idx
        if max_eidx is None:
            max_eidx = self.end_utterance_idx
        
        if not self.is_section_boundaries_valid():
            raise ValueError(f"Invalid topic-section boundaries. Cursor: {cursor}")
        if not self.is_section_boundaries_in_defined_interval(min_sidx, max_eidx):
            raise ValueError(f"Topic section boundaries not in passed interval: [{min_sidx}, {max_eidx}]. Cursor: {cursor}")

        if self.main_question is not None:
            if not self.main_question.is_section_boundaries_valid():
                raise ValueError(f"Invalid question-section boundaries. Cursor: {cursor}")
            if not self.is_qestion_in_topic_section():
                raise ValueError(f"Question section boundaries not in current topic boundaries. Cursor: {cursor}")

        for sub_section in list(self.sub_sections.values()):
            new_cursor: List[str] = copy(cursor) + [sub_section.id]
            sub_section.recursive_boundaries_validation(
                self.start_utterance_idx, self.end_utterance_idx, new_cursor)
        
        last_subsection_eidx: Union[None,int] = None
        for subsection_id in self.sub_sections_chronology:
            subsection: TopicSection = self.sub_sections[subsection_id]
            if (last_subsection_eidx is not None) and (subsection.start_utterance_idx <= last_subsection_eidx):
                raise ValueError(f"Invalid chronology of sections. Cursor: {cursor}")
            else:
                last_subsection_eidx = subsection.end_utterance_idx

@dataclass
class TopicsTree:
    id: str = 'root'

    sub_sections: Dict[str, TopicSection] = field(default_factory=lambda: dict())
    sub_sections_chronology: List[str] = field(default_factory=lambda: list())

    start_utterance_idx: Optional[int] = 0
    end_utterance_idx: Optional[int] = 0

    section_cursor: List[str] = field(default_factory=lambda: ['root'])

    def move_cursor_on_parent_section(self) -> None:
        if len(self.section_cursor) == 1:
            raise RuntimeError("Root is reached.")
        else:
            self.section_cursor.pop()

    def move_cursor_on_child_section(self, tsid: str) -> None:
        pointing_section: TopicSection = self.get_section()
        if tsid not in pointing_section.sub_sections_chronology:
            raise ValueError("Section with specified id is not exist in pointing section.")
        else:
            self.section_cursor.append(tsid)

    def add_topic_section(self, new_section: TopicSection) -> None:
        # дойти до нужной parent-секции по курсору
        current_section: Union[TopicSection, TopicsTree] = self.get_section()
        
        # добавить child-секциию в выбранную parent-секцию
        current_section.sub_sections[new_section.id] = deepcopy(new_section)
        current_section.sub_sections_chronology.append(new_section.id)
        self.move_cursor_on_child_section(new_section.id)
        
        # рекурсивно обновить границы секций-предков у добавленной child-секции
        self.update_related_sections_boundaries()
        self.validate_sections_boundaries()

    def add_question_info(self, question_info: QuestionSection) -> None:
        # дойти до нужной topic-секции по курсору
        current_section: Union[TopicSection, TopicsTree] = self.get_section()

        # добавить question-секцию
        current_section.main_question = deepcopy(question_info)

        # рекурсивно обновить границы topic-секций предков у добавленной question-секции
        self.update_related_sections_boundaries()
        self.validate_sections_boundaries()

    def get_related_sections_titles(self) -> List[str]:
        # TODO
        pass

    def get_section(self) -> Union[TopicSection, TopicsTree]:
        if self.section_cursor[0] != 'root':
            raise ValueError
        
        current_section: Union[TopicSection, TopicsTree] = self
        if len(self.section_cursor) > 1:
            for section_id in self.section_cursor[1:]:
                current_section = current_section.sub_sections[section_id]
        
        return current_section

    def update_related_sections_boundaries(self) -> None:
        current_section: TopicSection = self.get_section()
        new_end_utterance_idx: Union[None, int] = None
        if current_section.main_question is None:
            new_end_utterance_idx = current_section.end_utterance_idx
        else:
            new_end_utterance_idx = current_section.main_question.end_utterance_idx
            current_section.end_utterance_idx = new_end_utterance_idx
        
        base_cursor: List[str] = copy(self.section_cursor)
        while not isinstance(current_section, TopicsTree):
            self.move_cursor_on_parent_section()
            current_section: Union[TopicSection, TopicsTree] = self.get_section()
            current_section.end_utterance_idx = new_end_utterance_idx
            
        self.section_cursor = copy(base_cursor)
        
    def validate_sections_boundaries(self) -> None:
        section_sidx, section_eidx = self.start_utterance_idx, self.end_utterance_idx
        if not is_interval_valid(section_sidx, section_eidx):
            raise ValueError("Invalid root section boundaries.")
        
        last_subsection_eidx: Union[None,int] = None
        for subsection_id in self.sub_sections_chronology:
            subsection: TopicSection = self.sub_sections[subsection_id]
            new_cursor: List[str] = [self.id, subsection_id]

            subsection.recursive_boundaries_validation(
                self.start_utterance_idx, self.end_utterance_idx, new_cursor)
            
            if (last_subsection_eidx is not None) and (subsection.start_utterance_idx <= last_subsection_eidx):
                raise ValueError(f"Invalid chronology of sections in root.")
            else:
                last_subsection_eidx = subsection.end_utterance_idx


if __name__ == "__main__":
    topics_tree = TopicsTree()
    topics_tree.validate_sections_boundaries()