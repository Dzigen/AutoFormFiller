import json
from dataclasses import asdict
import pytest

import sys 
sys.path.insert(0, "../src/")
from information_extractor_2.TopicsTree import QuestionSection

from .cases import QS_VALIDATE_BOUNDARIES_TEST_CASES

@pytest.mark.parametrize("question_section, expected_validity",
                         QS_VALIDATE_BOUNDARIES_TEST_CASES)
def test_is_section_boundaries_valid(question_section: QuestionSection, expected_validity: bool):
    real_validity: bool = question_section.is_section_boundaries_valid()
    assert expected_validity == real_validity