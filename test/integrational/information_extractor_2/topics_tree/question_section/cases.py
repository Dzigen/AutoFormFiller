import sys 
from copy import deepcopy
sys.path.insert(0, "../../../../src/")

from ..general_examples import TOPIC_SECTION1_1, TOPIC_SECTION1_2, \
    TOPIC_SECTION1_3_1, TOPIC_SECTION1_3_2, TOPIC_SECTION1_4_1, \
        TOPIC_SECTION1_4_2, TOPIC_SECTION1_5

INVALID_QUESTION_SECTION1_1_C1 = deepcopy(TOPIC_SECTION1_1.main_question)
INVALID_QUESTION_SECTION1_1_C1.start_utterance_idx = -2

INVALID_QUESTION_SECTION1_1_C2 = deepcopy(TOPIC_SECTION1_1.main_question)
INVALID_QUESTION_SECTION1_1_C2.end_utterance_idx = -2

INVALID_QUESTION_SECTION1_1_C3 = deepcopy(TOPIC_SECTION1_1.main_question)
INVALID_QUESTION_SECTION1_1_C3.main_utterance_idx = -2

INVALID_QUESTION_SECTION1_1_C4 = deepcopy(TOPIC_SECTION1_1.main_question)
INVALID_QUESTION_SECTION1_1_C4.end_utterance_idx = 0

INVALID_QUESTION_SECTION1_1_C5 = deepcopy(TOPIC_SECTION1_1.main_question)
INVALID_QUESTION_SECTION1_1_C5.main_utterance_idx = 0

QS_VALIDATE_BOUNDARIES_TEST_CASES = [
    # positive tests
    (TOPIC_SECTION1_1.main_question, True),
    (TOPIC_SECTION1_2.main_question, True),
    (TOPIC_SECTION1_3_1.main_question, True),
    (TOPIC_SECTION1_3_2.main_question, True),
    (TOPIC_SECTION1_4_1.main_question, True),
    (TOPIC_SECTION1_4_2.main_question, True),
    (TOPIC_SECTION1_5.main_question, True),
    # negative tests
    ## отрицательное число 
    (INVALID_QUESTION_SECTION1_1_C1, False),
    (INVALID_QUESTION_SECTION1_1_C2, False),
    (INVALID_QUESTION_SECTION1_1_C3, False),
    ## некорректные границы
    (INVALID_QUESTION_SECTION1_1_C4, False),
    ## main_idx за границами интервала
    (INVALID_QUESTION_SECTION1_1_C5, False)

]
