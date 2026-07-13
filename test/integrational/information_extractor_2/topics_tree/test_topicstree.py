import json
from dataclasses import asdict
import pytest
from typing import Union, List

import sys 
sys.path.insert(0, "../src/")
from information_extractor_2.TopicsTree import TopicsTree, QuestionSection, TopicSection

from .cases import TT_VALIDATE_BOUNDARIES_TEST_CASES, \
    TT_GET_SECTION_TEST_CASES, TT_UPDATE_BOUNDARIES_TEST_CASES, \
        TT_MOVE_CURSOR_ON_PARENT_TEST_CASES, TT_MOVE_CURSOR_ON_CHILD_TEST_CASES, \
            TT_ADD_TOPIC_TEST_CASES, TT_ADD_QUESTION_TEST_CASES

@pytest.mark.parametrize("topic_tree, exception_expected",
                         TT_VALIDATE_BOUNDARIES_TEST_CASES)
def test_validate_sections_boundaries(topic_tree: TopicsTree, exception_expected: bool):
    try:
        topic_tree.validate_sections_boundaries()
    except ValueError as e:
        assert exception_expected
    else:
        assert not exception_expected

@pytest.mark.parametrize("topic_tree, expected_topic_id, exception_expected", TT_GET_SECTION_TEST_CASES)
def test_get_section(topic_tree: TopicsTree, expected_topic_id: str, exception_expected: bool):
    try:
        real_topicsection = topic_tree.get_section()
    except KeyError as e:
        assert exception_expected
    else:
        assert not exception_expected
        assert expected_topic_id == real_topicsection.id

@pytest.mark.parametrize("topic_tree", TT_UPDATE_BOUNDARIES_TEST_CASES)
def test_update_related_sections_boundaries(topic_tree: TopicsTree):
    
    topic_tree.update_related_sections_boundaries()

    try:
        topic_tree.validate_sections_boundaries()
    except ValueError:
        assert False
    else:
        assert True

    expected_end_idx: int = topic_tree.end_utterance_idx
    current_section: Union[TopicSection, None] = topic_tree.sub_sections[topic_tree.sub_sections_chronology[-1]]
    while current_section is not None:
        assert current_section.end_utterance_idx == expected_end_idx
        if len(current_section.sub_sections) > 0:
            current_section = current_section.sub_sections[current_section.sub_sections_chronology[-1]]
        else:
            if current_section.main_question is not None:
                assert current_section.main_question.end_utterance_idx == expected_end_idx
            current_section = None

@pytest.mark.parametrize("topic_tree, expected_cursor, exception_expected", TT_MOVE_CURSOR_ON_PARENT_TEST_CASES)
def test_move_cursor_on_parent_section(topic_tree: TopicsTree, expected_cursor: List[str], exception_expected: bool):
    try:
        topic_tree.move_cursor_on_parent_section()
    except RuntimeError as e:
        assert exception_expected
    else:
        assert not exception_expected
        assert topic_tree.section_cursor == expected_cursor

@pytest.mark.parametrize("topic_tree, tsid, expected_cursor, exception_expected", TT_MOVE_CURSOR_ON_CHILD_TEST_CASES)
def test_move_cursor_on_child_section(topic_tree: TopicsTree, tsid: str, expected_cursor: List[str], exception_expected: bool):
    try:
        topic_tree.move_cursor_on_child_section(tsid)
    except ValueError as e:
        assert exception_expected
    else:
        assert not exception_expected
        assert topic_tree.section_cursor == expected_cursor

@pytest.mark.parametrize("topic_tree, base_cursor, new_tsection", TT_ADD_TOPIC_TEST_CASES)
def test_add_topic_section(topic_tree: TopicsTree, base_cursor: List[str], new_tsection: TopicSection):
    try:
        topic_tree.section_cursor = base_cursor
        topic_tree.add_topic_section(new_tsection)
    except ValueError:
        assert False
    else:
        assert True

        added_section = topic_tree.get_section()
        assert new_tsection.id == added_section.id

@pytest.mark.parametrize("topic_tree, base_cursor, new_qsection", TT_ADD_QUESTION_TEST_CASES)
def test_add_question_info(topic_tree: TopicsTree, base_cursor: List[str], new_qsection: QuestionSection):
    try:
        topic_tree.section_cursor = base_cursor
        topic_tree.add_question_info(new_qsection)
    except ValueError:
        assert False
    else:
        assert True

        current_tsection = topic_tree.get_section()
        assert new_qsection.id == current_tsection.main_question.id