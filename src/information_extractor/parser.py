import os
from typing import TypedDict, Annotated, List
from dotenv import load_dotenv

from langchain_core.messages import BaseMessage, SystemMessage, HumanMessage
from langchain_ollama import ChatOllama
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages

from models import ClientData, ContactData, TourData, CommentData, TouristsData, TourPackageData

class AgentState(TypedDict):
    messages: Annotated[List[BaseMessage], add_messages]
    client: ClientData
    contact: ContactData
    tour: TourData
    tourists: TouristsData
    comment: CommentData
    tour_package: TourPackageData
    final_result: dict


class DialogueParser:

    def __init__(self, user: str | None = None):
        load_dotenv()
        if user is None:
            user = os.getenv("OLLAMA_USER")
        password = os.getenv("OLLAMA_PASSWORD")

        if not user or not password:
            raise ValueError("Не найдены переменные окружения OLLAMA_USER и OLLAMA_PASSWORD")

        self.llm = ChatOllama(
            model="gemma4:12b",
            base_url=f"http://{user}:{password}@172.20.6.160:11434",
            temperature=0.0,
            reasoning=False
        )

        self.prompts = {
            "client": """
Ты извлекаешь данные ОСНОВНОГО КЛИЕНТА — человека, который ОСТАВЛЯЕТ ЗАЯВКУ и чьи контакты указаны в конце диалога.
Клиент и туристы — это РАЗНЫЕ люди. Клиент — тот, кто говорит и оплачивает. Туристы — те, кто едет в тур.

Извлеки для клиента три отдельных поля:
- first_name (имя)
- last_name (фамилия)
- patronymic (отчество)

Если какое-либо из полей отсутствует в диалоге, верни для него значение None (в JSON это будет null).
Не выдумывай информацию. Не используй пустые строки или другие значения.
""",

            "contact": """
Ты извлекаешь контактные данные ОСНОВНОГО КЛИЕНТА:
- phone (номер телефона, в любом формате)
- email (адрес электронной почты)

Если телефон или email отсутствуют в диалоге, верни для них значение None.
Не используй пустые строки или другие значения.
""",

            "tour": """
"Ты извлекаешь название тура и дату поездки. Возможен случай, когда не сказано название тура, а его описание, тогда в это поле напиши описание, 
особенно образай внимание на место. Если нет — []. Даты нужны в числовом формате, если не указал год, то просто его не указывай. Если даты нет, то верни None",
Если какое-либо поле отсутствует, верни для него значение None.
Не придумывай информацию.
""",

            "comment": """
Ты извлекаешь дополнительные пожелания, особые требования, предпочтения или просьбы клиента.
Верни текст комментария одной строкой. Если таких пожеланий нет, верни значение None.
Не добавляй лишней информации, только то, что явно сказано клиентом.
""",

            "tourists": """
Ты извлекаешь СПИСОК всех ТУРИСТОВ — людей, которые ПОЕДУТ в тур в формате списка строк с полными именами.
ВНИМАНИЕ: Туристы могут отличаться от клиента (например, клиент покупает тур для семьи).
Верни список строк (например, ["Иван Петров", "Мария Смирнова"]).
Если туристы не перечислены явно, верни пустой список [].
Не добавляй клиента в список, если он не указан как турист.
""",

            "tour_package": """
Ты извлекаешь турпакеты — набор услуг, включённых в тур (например, ["проживание", "питание", "страховка"]).
Верни СПИСОК строк с перечислением этих услуг. Если турпакеты не упоминаются, верни пустой список [].
Не придумывай услуги — только то, что явно перечислено.
"""
        }

        self.graph = self._build_graph()

    def _build_graph(self):
        async def extract_client(state: AgentState) -> dict:
            messages = [SystemMessage(content=self.prompts["client"])] + state['messages']
            result = await self.llm.with_structured_output(ClientData).ainvoke(messages)
            return {"client": result}

        async def extract_contact(state: AgentState) -> dict:
            messages = [SystemMessage(content=self.prompts["contact"])] + state['messages']
            result = await self.llm.with_structured_output(ContactData).ainvoke(messages)
            return {"contact": result}

        async def extract_tour(state: AgentState) -> dict:
            messages = [SystemMessage(content=self.prompts["tour"])] + state['messages']
            result = await self.llm.with_structured_output(TourData).ainvoke(messages)
            return {"tour": result}

        async def extract_comment(state: AgentState) -> dict:
            messages = [SystemMessage(content=self.prompts["comment"])] + state['messages']
            result = await self.llm.with_structured_output(CommentData).ainvoke(messages)
            return {"comment": result}

        async def extract_tourists(state: AgentState) -> dict:
            client_obj = state.get('client')
            client_name = "Неизвестно"
            if client_obj and getattr(client_obj, 'first_name', None) not in (None, "Не указано"):
                client_name = f"{client_obj.first_name} {client_obj.last_name}".strip()

            dynamic_prompt = f"{self.prompts['tourists']}\n\nИМЯ КЛИЕНТА (не путать с туристами): {client_name}"
            messages = [SystemMessage(content=dynamic_prompt)] + state['messages']
            result = await self.llm.with_structured_output(TouristsData).ainvoke(messages)
            return {"tourists": result}

        async def extract_tour_package(state: AgentState) -> dict:
            messages = [SystemMessage(content=self.prompts["tour_package"])] + state['messages']
            result = await self.llm.with_structured_output(TourPackageData).ainvoke(messages)
            return {"tour_package": result}

        def aggregator(state: AgentState) -> dict:
            def safe_dump(obj, default_model):
                if obj is None:
                    return default_model().model_dump()
                return obj.model_dump()

            client = safe_dump(state.get('client'), ClientData)
            contact = safe_dump(state.get('contact'), ContactData)
            tour = safe_dump(state.get('tour'), TourData)
            comment = safe_dump(state.get('comment'), CommentData)
            tourists = safe_dump(state.get('tourists'), TouristsData)
            tour_package = safe_dump(state.get('tour_package'), TourPackageData)

            # Приводим список туристов к корректному формату
            if isinstance(tourists.get('tourists'), set):
                tourists['tourists'] = list(tourists['tourists'])
            elif not isinstance(tourists.get('tourists'), list):
                tourists['tourists'] = []

            if 'tour_package' in tour_package:
                if isinstance(tour_package['tour_package'], str):
                    tour_package['tour_package'] = [x.strip() for x in tour_package['tour_package'].split(',') if x.strip()]
                elif not isinstance(tour_package['tour_package'], list):
                    tour_package['tour_package'] = []

            final = {**client, **contact, **tour, **comment, **tourists, **tour_package}

            if not final.get('tourists') or final.get('tourists') == []:
                client_name_str = f"{final.get('last_name', '')} {final.get('first_name', '')}".strip()
                if client_name_str and client_name_str != "Не указано Не указано" and client_name_str != "":
                    final['tourists'] = [client_name_str]

            return {"final_result": final}

        graph = StateGraph(AgentState)

        graph.add_node("extract_client", extract_client)
        graph.add_node("extract_contact", extract_contact)
        graph.add_node("extract_tour", extract_tour)
        graph.add_node("extract_comment", extract_comment)
        graph.add_node("extract_tourists", extract_tourists)
        graph.add_node("extract_tour_package", extract_tour_package)
        graph.add_node("aggregator", aggregator)

        graph.add_edge(START, "extract_client")
        graph.add_edge("extract_client", "extract_contact")
        graph.add_edge("extract_client", "extract_tour")
        graph.add_edge("extract_client", "extract_comment")
        graph.add_edge("extract_client", "extract_tourists")
        graph.add_edge("extract_client", "extract_tour_package")

        graph.add_edge("extract_contact", "aggregator")
        graph.add_edge("extract_tour", "aggregator")
        graph.add_edge("extract_comment", "aggregator")
        graph.add_edge("extract_tourists", "aggregator")
        graph.add_edge("extract_tour_package", "aggregator")

        graph.add_edge("aggregator", END)

        return graph.compile()

    async def parse(self, dialogue_text: str) -> dict:
        """
        Асинхронный парсинг диалога.
        Возвращает словарь с полями:
        first_name, last_name, patronymic, phone, email,
        tour_name, date, comment, tourists (list), tour_package (list).
        """
        initial_state = {
            "messages": [HumanMessage(content=dialogue_text)],
            "client": None,
            "contact": None,
            "tour": None,
            "tourists": None,
            "comment": None,
            "tour_package": None,
            "final_result": {}
        }

        result = await self.graph.ainvoke(initial_state)
        return result["final_result"]