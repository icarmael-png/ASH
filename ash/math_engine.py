
import ast
import math
import operator


# Allowed mathematical operations
OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.FloorDiv: operator.floordiv,
}

# Allowed mathematical constants
CONSTANTS = {
    "pi": math.pi,
    "e": math.e,
}


def evaluate(node):

    if isinstance(node, ast.Constant):
        if type(node.value) not in (int, float):
            raise ValueError("Only numbers are allowed.")
        return node.value

    if isinstance(node, ast.BinOp):
        operation = OPERATORS.get(type(node.op))

        if operation is None:
            raise ValueError("Unsupported operation.")

        left = evaluate(node.left)
        right = evaluate(node.right)

        if isinstance(node.op, ast.Pow) and abs(right) > 100:
            raise ValueError("Exponent is too large.")

        result = operation(left, right)

        if not math.isfinite(result) or abs(result) > 1e100:
            raise ValueError("Result is outside the supported range.")

        return result

    if isinstance(node, ast.UnaryOp):
        value = evaluate(node.operand)

        if isinstance(node.op, ast.USub):
            return -value

        if isinstance(node.op, ast.UAdd):
            return value

    if isinstance(node, ast.Name):
        if node.id in CONSTANTS:
            return CONSTANTS[node.id]

    if isinstance(node, ast.Call):
        if not isinstance(node.func, ast.Name):
            raise ValueError("Unsupported function.")

        functions = {
            "sqrt": math.sqrt,
            "abs": abs,
            "round": round,
        }

        function = functions.get(node.func.id)

        if function is None:
            raise ValueError("Unsupported function.")

        if node.keywords:
            raise ValueError("Keyword arguments are not allowed.")

        arguments = [evaluate(arg) for arg in node.args]
        return function(*arguments)

    raise ValueError("Invalid mathematical expression.")


def calculate_math(expression):

    try:
        if not isinstance(expression, str) or len(expression) > 200:
            return "Invalid or excessively long expression."

        tree = ast.parse(expression, mode="eval")

        if sum(1 for _ in ast.walk(tree)) > 50:
            return "Expression is too complex."

        answer = evaluate(tree.body)

        if isinstance(answer, float):
            answer = round(answer, 10)

        return f"The answer is {answer}."

    except ZeroDivisionError:
        return "Error: Division by zero."

    except (ValueError, TypeError, OverflowError):
        return "I couldn't solve that expression."

    except SyntaxError:
        return "Invalid mathematical expression."
