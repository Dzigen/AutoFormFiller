import sys 
sys.path.insert(0, "../../../../src/")

from information_extractor_2.TopicsTree import TopicsTree, QuestionSection, TopicSection

######## [START] DIALOGUE EXAMPLE 1 [START] ##########

DIALOGUE_EXAMPLE1 = [
    {'role': 'Менеджер', 'message': 'Привет! Давайте заполним анкету. Начнём с личных данных?'},
    {'role': 'Клиент', 'message': 'Да, конечно.'},
    {'role': 'Менеджер', 'message': 'Ваше полное имя?'},
    {'role': 'Клиент', 'message': 'Иван Петров.'},
    {'role': 'Менеджер', 'message': 'Уточните пожалуйста, ваше отчество тоже надо указать.'},
    {'role': 'Клиент', 'message': 'Отчество — Сергеевич.'},
    {'role': 'Менеджер', 'message': 'Теперь укажите вашу дату рождения.'},
    {'role': 'Клиент', 'message': '1990 год.'},
    {'role': 'Менеджер', 'message': 'Полную дату, пожалуйста, день и месяц также нужны.'},
    {'role': 'Клиент', 'message': '15 мая 1990 года.'},
    {'role': 'Менеджер', 'message': 'Далее перейдём к контактной информации.'},
    {'role': 'Менеджер', 'message': 'Ваш адрес проживания?'},
    {'role': 'Клиент', 'message': 'Москва, ул. Ленина, дом 10, квартира 12.'},
    {'role': 'Менеджер', 'message': 'Подскажите ваш номер телефона и электронную почту.'},
    {'role': 'Клиент', 'message': 'Телефон +7(999)-123-45-67, почта ivan.petrov@example.com.'},
    {'role': 'Менеджер', 'message': 'Осталось уточнить информацию о вашей текущей занятости.'},
    {'role': 'Менеджер', 'message': 'Где вы работаете сейчас?' },
    {'role': 'Клиент', 'message': 'Я работаю в компании «Ромашка»'},
    {'role': 'Менеджер', 'message': 'А какую должность занимаете?'},
    {'role': 'Клиент', 'message': 'Менеджер отдела продаж.'},
    {'role': 'Менеджер', 'message': 'Спасибо большое! Все данные внесены корректно?'},
    {'role': 'Клиент', 'message': 'Всё верно!'}
]

##


TOPIC_SECTION1_1 = TopicSection(
    title="Запрос полного имени клиента",
    main_utterance_idx=2,
    start_utterance_idx=2,
    end_utterance_idx=5,
    main_question=QuestionSection(
        main_utterance_idx=2,
        start_utterance_idx=2,
        end_utterance_idx=5,
        extracted_information="Клиента зовут Иван Сергеевич Петров."
    )
)

###

TOPIC_SECTION1_2 = TopicSection(
    title="Запрос даты рождения клиента",
    main_utterance_idx=6,
    start_utterance_idx=6,
    end_utterance_idx=9,
    main_question=QuestionSection(
        main_utterance_idx=6,
        start_utterance_idx=6,
        end_utterance_idx=9,
        extracted_information="Дата рождения клиента 15 мая 1990 года."
    )
)

###

TOPIC_SECTION1_3_1 = TopicSection(
    title="Запрос адреса проживания клиента",
    main_utterance_idx=11,
    start_utterance_idx=11,
    end_utterance_idx=12,
    main_question=QuestionSection(
        main_utterance_idx=11,
        start_utterance_idx=11,
        end_utterance_idx=12,
        extracted_information="Клиент проживает по адресу: Москва, ул. Ленина, дом 10, квартира 12."
    )
)

TOPIC_SECTION1_3_2 = TopicSection(
    title="Запрос электронной почты и номера телефона клиента",
    main_utterance_idx=13,
    start_utterance_idx=13,
    end_utterance_idx=14,
    main_question=QuestionSection(
        main_utterance_idx=13,
        start_utterance_idx=13,
        end_utterance_idx=14,
        extracted_information="Телефон клиента: +7(999)-123-45-67. Почта клиента: ivan.petrov@example.com."
    )
)

TOPIC_SECTION1_3 = TopicSection(
    title="Запрос контактной информации у клиента",
    main_utterance_idx=10,
    start_utterance_idx=10,
    end_utterance_idx=14,
    sub_sections={TOPIC_SECTION1_3_1.id: TOPIC_SECTION1_3_1, TOPIC_SECTION1_3_2.id: TOPIC_SECTION1_3_2},
    sub_sections_chronology=[TOPIC_SECTION1_3_1.id, TOPIC_SECTION1_3_2.id]
)

###

TOPIC_SECTION1_4_1 = TopicSection(
    title="Запрос текущего места работы клиента.",
    main_utterance_idx=16,
    start_utterance_idx=16,
    end_utterance_idx=17,
    main_question=QuestionSection(
        main_utterance_idx=16,
        start_utterance_idx=16,
        end_utterance_idx=17,
        extracted_information="Клиент работает в компании «Ромашка»"
    )
)

TOPIC_SECTION1_4_2 = TopicSection(
    title="Запрос текущей должности клиента на работе.",
    main_utterance_idx=18,
    start_utterance_idx=18,
    end_utterance_idx=19,
    main_question=QuestionSection(
        main_utterance_idx=18,
        start_utterance_idx=18,
        end_utterance_idx=19,
        extracted_information="Клиент занимает должность менеджера отдела продаж."
    )
)

TOPIC_SECTION1_4 = TopicSection(
    title="Запрос информации у клиента о его текущей занятости",
    main_utterance_idx=15,
    start_utterance_idx=15,
    end_utterance_idx=19,
    
    sub_sections={TOPIC_SECTION1_4_1.id: TOPIC_SECTION1_4_1, TOPIC_SECTION1_4_2.id: TOPIC_SECTION1_4_2},
    sub_sections_chronology=[TOPIC_SECTION1_4_1.id, TOPIC_SECTION1_4_2.id]
)

###

TOPIC_SECTION1_5 = TopicSection(
    title="Уточнение корректности раннее присланных данных клиентом",
    main_utterance_idx=20,
    start_utterance_idx=20,
    end_utterance_idx=21,
    main_question=QuestionSection(
        main_utterance_idx=20,
        start_utterance_idx=20,
        end_utterance_idx=21,
        extracted_information="Ранее внесённые/указанные клиентов данные верны."
    )
)

###

TOPIC_SECTION1 = TopicSection(
    title="Личные данные клиента",
    main_utterance_idx=0,
    start_utterance_idx=0,
    end_utterance_idx=21,
    sub_sections={
        TOPIC_SECTION1_1.id: TOPIC_SECTION1_1, TOPIC_SECTION1_2.id: TOPIC_SECTION1_2, 
        TOPIC_SECTION1_3.id: TOPIC_SECTION1_3, TOPIC_SECTION1_4.id: TOPIC_SECTION1_4,
        TOPIC_SECTION1_5.id: TOPIC_SECTION1_5},
    sub_sections_chronology=[
        TOPIC_SECTION1_1.id, TOPIC_SECTION1_2.id, 
        TOPIC_SECTION1_3.id, TOPIC_SECTION1_4.id, 
        TOPIC_SECTION1_5.id
    ]

)


TOPICS_TREE1 = TopicsTree(
    start_utterance_idx=0,
    end_utterance_idx=21,
    sub_sections={TOPIC_SECTION1.id: TOPIC_SECTION1},
    sub_sections_chronology=[TOPIC_SECTION1.id]
)

#print(json.dumps(asdict(TOPICS_TREE1), indent=4, ensure_ascii=False))

######## [END] DIALOGUE EXAMPLE 1 [END] ##########