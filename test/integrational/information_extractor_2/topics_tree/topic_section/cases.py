import sys 
from copy import deepcopy
sys.path.insert(0, "../../../../src/")

from ..general_examples import TOPIC_SECTION1_1, \
    TOPIC_SECTION1, TOPIC_SECTION1_4, TOPIC_SECTION1_4_1, \
        TOPIC_SECTION1_2, TOPIC_SECTION1_3

########

INVALID_TOPIC_SECTION1_1_C1 = deepcopy(TOPIC_SECTION1_1)
INVALID_TOPIC_SECTION1_1_C1.start_utterance_idx = -2

INVALID_TOPIC_SECTION1_1_C2 = deepcopy(TOPIC_SECTION1_1)
INVALID_TOPIC_SECTION1_1_C2.end_utterance_idx = -2

INVALID_TOPIC_SECTION1_1_C3 = deepcopy(TOPIC_SECTION1_1)
INVALID_TOPIC_SECTION1_1_C3.main_utterance_idx = -2

INVALID_TOPIC_SECTION1_1_C4 = deepcopy(TOPIC_SECTION1_1)
INVALID_TOPIC_SECTION1_1_C4.end_utterance_idx = 0

INVALID_TOPIC_SECTION1_1_C5 = deepcopy(TOPIC_SECTION1_1)
INVALID_TOPIC_SECTION1_1_C5.main_utterance_idx = 0

TS_VALIDATE_BOUNDARIES_TEST_CASES = [
    # positive tests
    (TOPIC_SECTION1_1, True),
    # negative tests
    ## отрицательное число 
    (INVALID_TOPIC_SECTION1_1_C1, False),
    (INVALID_TOPIC_SECTION1_1_C2, False),
    (INVALID_TOPIC_SECTION1_1_C3, False),
    ## некорректные границы
    (INVALID_TOPIC_SECTION1_1_C4, False),
    ## main_idx за границами интервала
    (INVALID_TOPIC_SECTION1_1_C5, False)
]

########

INVALID_TOPIC_SECTION1_1_C6 = deepcopy(TOPIC_SECTION1_1)
INVALID_TOPIC_SECTION1_1_C6.main_question.start_utterance_idx = 0

INVALID_TOPIC_SECTION1_1_C7 = deepcopy(TOPIC_SECTION1_1)
INVALID_TOPIC_SECTION1_1_C7.main_question.end_utterance_idx = 7

TS_QUESTION_IN_TOPIC_SECTION_TEST_CASES = [
    # positive tests
    (TOPIC_SECTION1_1, True),
    # negative tests
    (INVALID_TOPIC_SECTION1_1_C6, False),
    (INVALID_TOPIC_SECTION1_1_C7, False),
]

########

TS_SECTION_BOUNDARIES_IN_INTERVAL_TEST_CASES = [
    # positive tests
    (TOPIC_SECTION1_1, 0, 10, True),
    # negative tests
    (TOPIC_SECTION1_1, 3, 5, False),
    (TOPIC_SECTION1_1, 0, 4, False),
]

########


INVALID_TOPIC_SECTION1_C1 = deepcopy(TOPIC_SECTION1)
INVALID_TOPIC_SECTION1_C1.sub_sections[TOPIC_SECTION1_4.id].sub_sections[TOPIC_SECTION1_4_1.id].start_utterance_idx = 19

INVALID_TOPIC_SECTION1_C2 = deepcopy(TOPIC_SECTION1)
INVALID_TOPIC_SECTION1_C2.sub_sections[TOPIC_SECTION1_4.id].sub_sections[TOPIC_SECTION1_4_1.id].start_utterance_idx = 14

INVALID_TOPIC_SECTION1_C3 = deepcopy(TOPIC_SECTION1)
INVALID_TOPIC_SECTION1_C3.sub_sections[TOPIC_SECTION1_4.id].sub_sections[TOPIC_SECTION1_4_1.id].main_utterance_idx = 14

INVALID_TOPIC_SECTION1_C4 = deepcopy(TOPIC_SECTION1)
INVALID_TOPIC_SECTION1_C4.sub_sections[TOPIC_SECTION1_4.id].sub_sections[TOPIC_SECTION1_4_1.id].main_question.start_utterance_idx = -10

INVALID_TOPIC_SECTION1_C5 = deepcopy(TOPIC_SECTION1)
INVALID_TOPIC_SECTION1_C5.sub_sections[TOPIC_SECTION1_4.id].sub_sections[TOPIC_SECTION1_4_1.id].main_question.start_utterance_idx = 15

INVALID_TOPIC_SECTION1_C6 = deepcopy(TOPIC_SECTION1)
INVALID_TOPIC_SECTION1_C6.sub_sections[TOPIC_SECTION1_4.id].sub_sections[TOPIC_SECTION1_4_1.id].main_question.main_utterance_idx = 19

INVALID_TOPIC_SECTION1_C7 = deepcopy(TOPIC_SECTION1)
INVALID_TOPIC_SECTION1_C7.sub_sections_chronology[1] = TOPIC_SECTION1_4.id
INVALID_TOPIC_SECTION1_C7.sub_sections_chronology[3] = TOPIC_SECTION1_2.id

TS_RECURSIVE_BOUNDARIES_VALIDATION_TEST_CASES = [
    # positive cases
    ## only main question
    (TOPIC_SECTION1_1, False),
    ## main question and one-level subsections
    (TOPIC_SECTION1_3, False),
    ## main question and two-level subsections
    (TOPIC_SECTION1, False),
    # negative cases
    ## invalid topic-subsection boundaries
    (INVALID_TOPIC_SECTION1_C1, True),
    ## topic-subsection boundaries not in defined interval
    (INVALID_TOPIC_SECTION1_C2, True),
    ## topic-subsection main idx is outside boundaries
    (INVALID_TOPIC_SECTION1_C3, True),
    ## invalid question-subsection boundaries
    (INVALID_TOPIC_SECTION1_C4, True),
    ## question-subsection boundaries not in defined interval
    (INVALID_TOPIC_SECTION1_C5, True),
    ## question-subsection main idx is outside boundaries
    (INVALID_TOPIC_SECTION1_C6, True),
    ## invalid chronology
    (INVALID_TOPIC_SECTION1_C7, True)

]
