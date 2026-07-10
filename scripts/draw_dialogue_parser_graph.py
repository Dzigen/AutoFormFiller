from langchain_core.runnables.graph import MermaidDrawMethod

import sys
sys.path.insert(0, "../")
from DialogueParsingGraph import DIALOGUE_PARSING_GRAPH

if __name__ == "__main__":
    graph = DIALOGUE_PARSING_GRAPH.compile()

    png_bytes = graph.get_graph().draw_mermaid_png() #draw_method=MermaidDrawMethod.PYPPETEER)
    with open("dialogue_parser_graph.png", "wb") as f:
        f.write(png_bytes)