from crewai.tools import BaseTool


class CalculatorTool(BaseTool):
    name: str = "calculate"
    description: str = "Perform arithmetic calculations."

    def _run(self, expression: str) -> str:
        try:
            return str(eval(expression))
        except Exception as e:
            return f"Error: {e}"

    async def _arun(self, expression: str) -> str:
        raise NotImplementedError("Async calc not implemented")
