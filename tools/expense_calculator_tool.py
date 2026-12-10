from utils.expense_calculator import Calculator
from typing import List
from langchain.tools import tool

class CalculatorTool:
    def __init__(self):
        self.calculator = Calculator()
        self.calculator_tool_list = self._setup_tools()

    def _setup_tools(self) -> List:
        """Setup all tools for the calculator tool"""
        @tool
        def estimate_total_hotel_cost(price_per_night:str, total_days:float) -> float:
            """Calculate total hotel cost"""
            print(f"Estimating total hotel cost for {total_days} days at ${price_per_night} per night")
            l_price = ""
            for i in price_per_night:
                if i.isdigit() or i == ".":
                    l_price += i
            if l_price[-1] == ".":
                l_price += "0"
                raise ValueError(f"Invalid price per night: {price_per_night}")
            return self.calculator.multiply(float(l_price), total_days)
        
        @tool
        def calculate_total_expense(costs: list[float]) -> float:
            """Calculate total expense of the trip"""
            print(f"Calculating total expense for costs: {costs}")
            return self.calculator.calculate_total(costs)
        
        @tool
        def calculate_daily_expense_budget(total_cost: float, days: int) -> float:
            """Calculate daily expense"""
            print(f"Calculating daily expense budget for total cost: {total_cost} and days: {days}")
            return self.calculator.calculate_daily_budget(total_cost, days)
        
        return [estimate_total_hotel_cost, calculate_total_expense, calculate_daily_expense_budget]