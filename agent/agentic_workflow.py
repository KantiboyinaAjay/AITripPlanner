
from utils.model_loader import ModelLoader
from prompt_library.prompt import SYSTEM_PROMPT
from langgraph.graph import StateGraph, MessagesState, END, START
from langgraph.prebuilt import ToolNode, tools_condition
# from tools.weather_info_tool import WeatherInfoTool
# from tools.place_search_tool import PlaceSearchTool
# from tools.currency_conversion_tool import CurrencyConversionTool
# from tools.expense_calculator_tool import ExpenseCalculatorTool

class GraphGuilder():
    def __init__(self, model_provider: str = "groq"):
        self.tools = [
            # WeatherInfoTool(),
            # PlaceSearchTool(),
            # CurrencyConversionTool(),
            # ExpenseCalculatorTool()
        ]
        self.system_prompt = SYSTEM_PROMPT

    def agent_function(self, state: MessagesState):
        user_question = state["messages"]
        input_question = [self.system_prompt] + user_question
        response = self.llm_with_tools.invoke(input_question)
        return {"messages": [response]}

    def build_graph(self):
        graph_builder = StateGraph(MessagesState)

        graph_builder.add_node("agent", self.agent_function)
        graph_builder.add_node("tool_node", ToolNode(tools = self.tools))
        graph_builder.add_edge(START,"agent")
        graph_builder.add_conditional_edges("agent", tools_condition)
        graph_builder.add_edge("tool_node", "agent")
        graph_builder.add_edge("agent",END)

        self.graph = graph_builder.compile()
        return self.graph

    def __call__(self):
        return self.build_graph()