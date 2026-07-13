import json
from dataclasses import asdict
import pytest

import sys 
sys.path.insert(0, "../src/")
from information_extractor_2.TopicsTree import TopicSection

from .cases import TS_VALIDATE_BOUNDARIES_TEST_CASES, \
    TS_QUESTION_IN_TOPIC_SECTION_TEST_CASES, \
        TS_SECTION_BOUNDARIES_IN_INTERVAL_TEST_CASES, \
            TS_RECURSIVE_BOUNDARIES_VALIDATION_TEST_CASES

@pytest.mark.parametrize("topic_section, expected_validity",
                         TS_VALIDATE_BOUNDARIES_TEST_CASES)
def test_is_section_boundaries_valid(topic_section: TopicSection, expected_validity: bool):
    real_validity: bool = topic_section.is_section_boundaries_valid()
    assert expected_validity == real_validity

@pytest.mark.parametrize("topic_section, expected_validity",
                         TS_QUESTION_IN_TOPIC_SECTION_TEST_CASES)
def test_is_qestion_in_topic_section(topic_section: TopicSection, expected_validity: bool):
    real_validity: bool = topic_section.is_qestion_in_topic_section()
    assert expected_validity == real_validity

@pytest.mark.parametrize("topic_section, min_sidx, max_eidx, expected_validity",
                         TS_SECTION_BOUNDARIES_IN_INTERVAL_TEST_CASES)
def test_is_section_boundaries_in_defined_interval(topic_section: TopicSection, min_sidx: int, max_eidx: int, expected_validity: bool):
    real_validity: bool = topic_section.is_section_boundaries_in_defined_interval(min_sidx, max_eidx)
    assert expected_validity == real_validity

@pytest.mark.parametrize("topic_section, exception_expected",
                         TS_RECURSIVE_BOUNDARIES_VALIDATION_TEST_CASES)
def test_recursive_boundaries_validation(topic_section: TopicSection, exception_expected: bool):
    try:
        topic_section.recursive_boundaries_validation()
    except ValueError:
        assert exception_expected
    else:
        assert not exception_expected
