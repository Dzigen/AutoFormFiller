import sys 
from copy import deepcopy
sys.path.insert(0, "../../../../src/")

from information_extractor_2.TopicsTree import TopicsTree, TopicSection, QuestionSection

from .general_examples import TOPICS_TREE1, TOPIC_SECTION1, \
    TOPIC_SECTION1_4, TOPIC_SECTION1_1

INVALID_TOPICS_TREE1_C1 = deepcopy(TOPICS_TREE1)
INVALID_TOPICS_TREE1_C1.start_utterance_idx = -5

INVALID_TOPICS_TREE1_C2 = deepcopy(TOPICS_TREE1)
INVALID_TOPICS_TREE1_C2.start_utterance_idx = 25

INVALID_TOPICS_TREE1_C3 = ... # TODO

TT_VALIDATE_BOUNDARIES_TEST_CASES = [
    # positive case
    (TOPICS_TREE1, False),
    # negative case
    ## invalid boundaries
    (INVALID_TOPICS_TREE1_C1, True),
    (INVALID_TOPICS_TREE1_C2, True)
    ## invalid chronology
    #(INVALID_TOPICS_TREE1_C3, True)
]

#############

TOPICS_TREE1_GS_C1 = deepcopy(TOPICS_TREE1)

TOPICS_TREE1_GS_C2 = deepcopy(TOPICS_TREE1)
TOPICS_TREE1_GS_C2.section_cursor.append(TOPIC_SECTION1.id)

TOPICS_TREE1_GS_C3 = deepcopy(TOPICS_TREE1)
TOPICS_TREE1_GS_C3.section_cursor.append(TOPIC_SECTION1.id)
TOPICS_TREE1_GS_C3.section_cursor.append(TOPIC_SECTION1_4.id)

TOPICS_TREE1_GS_C4 = deepcopy(TOPICS_TREE1)
TOPICS_TREE1_GS_C4.section_cursor.append("not_existing_id")

TT_GET_SECTION_TEST_CASES = [
    # positive cases
    ## cursor on root
    (TOPICS_TREE1_GS_C1, 'root', False),
    ## cursor on one-level subsection
    (TOPICS_TREE1_GS_C2, TOPIC_SECTION1.id, False),
    ## cursor on two-level subsection
    (TOPICS_TREE1_GS_C3, TOPIC_SECTION1_4.id, False),
    # negative cases
    ## invalid cursor value
    (TOPICS_TREE1_GS_C4, None, True)
]

#############

TOPIC_SECTION2 = TopicSection(
    title="test",
    main_utterance_idx=0,
    start_utterance_idx=0,
    end_utterance_idx=0
)

TOPICS_TREE2_UB_C1 = TopicsTree(
    start_utterance_idx=0,
    end_utterance_idx=0,
    section_cursor=['root', TOPIC_SECTION2.id],
    
    sub_sections={TOPIC_SECTION2.id: deepcopy(TOPIC_SECTION2)},
    sub_sections_chronology=[TOPIC_SECTION2.id]
)

##

TOPICS_TREE3_UB_C2 = TopicsTree(
    start_utterance_idx=0,
    end_utterance_idx=0,
    section_cursor=['root', TOPIC_SECTION2.id],

    sub_sections={TOPIC_SECTION2.id: deepcopy(TOPIC_SECTION2)},
    sub_sections_chronology=[TOPIC_SECTION2.id]
)

##

QUESTION_SECTION3 = QuestionSection(
    main_utterance_idx=0,
    start_utterance_idx=0,
    end_utterance_idx=4
)
TOPICS_TREE3_UB_C2.sub_sections[TOPIC_SECTION2.id].main_question = QUESTION_SECTION3

##

TOPIC_SECTION4_1 = TopicSection(
    title="test title",
    start_utterance_idx=5,
    main_utterance_idx=5,
    end_utterance_idx=5
)

TOPIC_SECTION4 = TopicSection(
    title="test title",
    start_utterance_idx=0,
    main_utterance_idx=0,
    end_utterance_idx=4,
    main_question=QUESTION_SECTION3,
    sub_sections={TOPIC_SECTION4_1.id: TOPIC_SECTION4_1},
    sub_sections_chronology=[TOPIC_SECTION4_1.id]
)

TOPICS_TREE4_UB_C3 = TopicsTree(
    start_utterance_idx=0,
    end_utterance_idx=4,
    section_cursor=['root', TOPIC_SECTION4.id, TOPIC_SECTION4_1.id],

    sub_sections={TOPIC_SECTION4.id: deepcopy(TOPIC_SECTION4)},
    sub_sections_chronology=[TOPIC_SECTION4.id]
)

##

TOPIC_SECTION5_2 = TopicSection(
    title="example title",
    start_utterance_idx=9,
    main_utterance_idx=9,
    end_utterance_idx=9
)

QUESTION_SECTION5_1 = QuestionSection(
    start_utterance_idx=5,
    main_utterance_idx=5,
    end_utterance_idx=8
)

TOPIC_SECTION5_1 = TopicSection(
    title="example title",
    start_utterance_idx=5,
    end_utterance_idx=8,
    main_utterance_idx=5,
    main_question=QUESTION_SECTION5_1
)

QUESTION_SECTION5 = QuestionSection(
    start_utterance_idx=0,
    main_utterance_idx=0,
    end_utterance_idx=4
)

TOPIC_SECTION5 = TopicSection(
    title="example title",
    start_utterance_idx=0,
    main_utterance_idx=0,
    end_utterance_idx=8,
    main_question=QUESTION_SECTION5,
    sub_sections={TOPIC_SECTION5_1.id: TOPIC_SECTION5_1, TOPIC_SECTION5_2.id: TOPIC_SECTION5_2},
    sub_sections_chronology=[TOPIC_SECTION5_1.id, TOPIC_SECTION5_2.id] 
)

TOPICS_TREE5_UB_C3 = TopicsTree(
    start_utterance_idx=0,
    end_utterance_idx=8,
    section_cursor=['root', TOPIC_SECTION5.id, TOPIC_SECTION5_2.id],
    sub_sections={TOPIC_SECTION5.id: TOPIC_SECTION5},
    sub_sections_chronology=[TOPIC_SECTION5.id]
)

##

TT_UPDATE_BOUNDARIES_TEST_CASES = [
    # добавление пустой topic-секции в root
    TOPICS_TREE2_UB_C1,
    # добавление question-секции в пустую topic-секцию
    TOPICS_TREE3_UB_C2,
    # добавление пустой subtopic-секции в непустую (c question-секцией) topic-секцию
    TOPICS_TREE4_UB_C3,
    # добавление пустой subtopic-секции в непустую (c question-секцией и непустой subtopic-секцией) topic-секцию
    TOPICS_TREE5_UB_C3,
]

#############

TOPICS_TREE1_MCP_C1 = deepcopy(TOPICS_TREE1) 
TOPICS_TREE1_MCP_C1.section_cursor = ['root', TOPIC_SECTION1.id]

TOPICS_TREE1_MCP_C2 = deepcopy(TOPICS_TREE1) 
TOPICS_TREE1_MCP_C2.section_cursor = ['root', TOPIC_SECTION1.id, TOPIC_SECTION1_1.id]

TOPICS_TREE1_MCP_C3 = deepcopy(TOPICS_TREE1) 
TOPICS_TREE1_MCP_C3.section_cursor = ['root']

# topic_tree, expected_cursor, exception_expected
TT_MOVE_CURSOR_ON_PARENT_TEST_CASES = [
    # positive cases
    (TOPICS_TREE1_MCP_C1, ['root'], False),
    (TOPICS_TREE1_MCP_C2, ['root', TOPIC_SECTION1.id], False),
    # negative cases
    ## root is reached
    (TOPICS_TREE1_MCP_C3, None, True)
]

#############

TOPICS_TREE1_MCC_C1 = deepcopy(TOPICS_TREE1) 
TOPICS_TREE1_MCC_C1.section_cursor = ['root']

TOPICS_TREE1_MCC_C2 = deepcopy(TOPICS_TREE1) 
TOPICS_TREE1_MCC_C2.section_cursor = ['root', TOPIC_SECTION1.id]

# topic_tree, tsid, expected_cursor, exception_expected
TT_MOVE_CURSOR_ON_CHILD_TEST_CASES = [
    # positive cases
    (TOPICS_TREE1_MCC_C1, TOPIC_SECTION1.id, ['root', TOPIC_SECTION1.id], False),
    (TOPICS_TREE1_MCC_C2, TOPIC_SECTION1_1.id, ['root', TOPIC_SECTION1.id, TOPIC_SECTION1_1.id], False),
    # negative cases
    # tsid is not exist
    (TOPICS_TREE1_MCC_C2, "not existed id", None, True)
]

#############

TOPIC_SECTION7 = TopicSection(
    title='test title',
    start_utterance_idx=0,
    end_utterance_idx=0,
    main_utterance_idx=0
)

TOPIC_SECTION7_1 = TopicSection(
    title='test title',
    start_utterance_idx=1,
    end_utterance_idx=1,
    main_utterance_idx=1
)

TOPICS_TREE7_AD_C1 = TopicsTree(
    start_utterance_idx=0,
    end_utterance_idx=0
)

TOPICS_TREE8_AD_C2 = TopicsTree(
    start_utterance_idx=0,
    end_utterance_idx=0,
    sub_sections={TOPIC_SECTION7.id: deepcopy(TOPIC_SECTION7)},
    sub_sections_chronology=[TOPIC_SECTION7.id]
)

TOPIC_SECTION9 = TopicSection(
    title="test title",
    start_utterance_idx=0,
    main_utterance_idx=0,
    end_utterance_idx=0,
    main_question=QuestionSection(
        start_utterance_idx=0,
        end_utterance_idx=4,
        main_utterance_idx=0
    )
)

TOPIC_SECTION9_1 = TopicSection(
    title="test title",
    start_utterance_idx=5,
    main_utterance_idx=5,
    end_utterance_idx=5,
)

TOPICS_TREE9_AD_C2 = TopicsTree(
    start_utterance_idx=0,
    end_utterance_idx=0,
    sub_sections={TOPIC_SECTION9.id: deepcopy(TOPIC_SECTION9)},
    sub_sections_chronology=[TOPIC_SECTION9.id]
)

# topic_tree, base_cursor, new_tsection
TT_ADD_TOPIC_TEST_CASES = [
    # добавить topic-секцию в пустую topics_tree
    (TOPICS_TREE7_AD_C1, ['root'], TOPIC_SECTION7),
    # добавить сецию в пустую topic-секцию
    (TOPICS_TREE8_AD_C2, ['root', TOPIC_SECTION7.id], TOPIC_SECTION7_1),
    # добавить сецию в непустую topic-секцию
    (TOPICS_TREE9_AD_C2, ['root', TOPIC_SECTION9.id], TOPIC_SECTION9_1),
]

#############

QUESTION_SECTION2 = QuestionSection(
    main_utterance_idx=0,
    start_utterance_idx=0,
    end_utterance_idx=4
)

TOPICS_TREE6_AQ_C1 = TopicsTree(
    start_utterance_idx=0,
    end_utterance_idx=0,
    sub_sections={TOPIC_SECTION2.id: TOPIC_SECTION2},
    sub_sections_chronology=[TOPIC_SECTION2.id]
)

# topic_tree, base_cursor, new_qsection
TT_ADD_QUESTION_TEST_CASES = [
    # добавить question-секцию в пустую topic-секцию
    (TOPICS_TREE6_AQ_C1, ['root', TOPIC_SECTION2.id],QUESTION_SECTION2)
]