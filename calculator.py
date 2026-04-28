import math
import operator
from dataclasses import dataclass, field
from typing import List, Callable, Dict, Union
from datetime import datetime


@dataclass
class Calculation:
    expression: str
    result: Union[float, str]
    timestamp: str = field(default_factory=lambda: datetime.now().strftime("%H:%M:%S"))
    success: bool = True


class Calculator:
    def __init__(self):
        self.history: List[Calculation] = []
        self._operators: Dict[str, Callable] = {
            '+': operator.add,
            '-': operator.sub,
            '*': operator.mul,
            '/': operator.truediv,
            '//': operator.floordiv,
            '%': operator.mod,
            '**': operator.pow,
        }
        self._functions: Dict[str, Callable] = {
            'sin': math.sin,
            'cos': math.cos,
            'tan': math.tan,
            'log': math.log10,
            'ln': math.log,
            'sqrt': math.sqrt,
            'abs': abs,
            'factorial': math.factorial,
            'rad': math.radians,
            'deg': math.degrees,
        }
        self._constants: Dict[str, float] = {
            'pi': math.pi,
            'e': math.e,
        }

    def evaluate(self, expression: str) -> str:
        """Safely evaluate a mathematical expression."""
        expression = expression.strip().lower()
        if not expression:
            return "Error: Empty expression"

        try:
            # Replace constants
            for name, value in self._constants.items():
                expression = expression.replace(name, str(value))

            # Replace functions (e.g., sin(30) -> math.sin(math.radians(30)) for deg mode)
            # For simplicity, functions expect radians unless wrapped
            safe_dict = {
                '__builtins__': {},
                'math': math,
            }
            safe_dict.update(self._functions)
            safe_dict.update(self._operators)
            safe_dict.update(self._constants)

            # Security: only allow specific characters
            allowed_chars = set('0123456789+-*/.()%, **<>=')
            allowed_chars.update('abcdefghijklmnopqrstuvwxyz_ ')
            
            if not all(c in allowed_chars for c in expression):
                raise ValueError("Invalid characters in expression")

            result = eval(expression, safe_dict)
            
            # Format result
            if isinstance(result, float):
                if result.is_integer():
                    result = int(result)
                else:
                    result = round(result, 10)
            
            calc = Calculation(expression=expression, result=result)
            self.history.append(calc)
            return str(result)
            
        except ZeroDivisionError:
            calc = Calculation(expression=expression, result="Error: Division by zero", success=False)
            self.history.append(calc)
            return "Error: Division by zero"
        except Exception as e:
            calc = Calculation(expression=expression, result=f"Error: {str(e)}", success=False)
            self.history.append(calc)
            return f"Error: {str(e)}"

    def get_history(self, limit: int = 10) -> List[Calculation]:
        """Return last N calculations."""
        return self.history[-limit:]

    def clear_history(self):
        """Clear all history."""
        self.history.clear()

    def get_stats(self) -> dict:
        """Return usage statistics."""
        total = len(self.history)
        successful = sum(1 for c in self.history if c.success)
        return {
            "total": total,
            "successful": successful,
            "failed": total - successful,
        }