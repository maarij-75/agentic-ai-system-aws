import ast
import operator
import os
import shutil

# TOOL 1: Calculator

OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def calculate(expression):
    tree = ast.parse(expression, mode="eval")

    def evaluate(node):
        if isinstance(node, ast.Expression):
            return evaluate(node.body)

        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value

        if isinstance(node, ast.BinOp):
            op = type(node.op)

            if op not in OPERATORS:
                raise ValueError("Unsupported operator")

            if op is ast.Pow and abs(evaluate(node.right)) > 10:
                raise ValueError("Exponent too large")

            return OPERATORS[op](
                evaluate(node.left),
                evaluate(node.right)
            )

        if isinstance(node, ast.UnaryOp):
            op = type(node.op)

            if op not in OPERATORS:
                raise ValueError("Unsupported operator")

            return OPERATORS[op](evaluate(node.operand))

        raise ValueError("Invalid mathematical expression")

    result = evaluate(tree)

    if isinstance(result, (int, float)) and abs(result) > 1e100:
        raise ValueError("Result too large")

    return {"result": result}


# TOOL 2: Server Monitor

def server_monitor():
    memory = {}

    with open("/proc/meminfo") as file:
        for line in file:
            key, value = line.split(":", 1)
            if key in ("MemTotal", "MemAvailable"):
                memory[key] = int(value.strip().split()[0])

    disk = shutil.disk_usage("/")

    with open("/proc/uptime") as file:
        uptime = float(file.read().split()[0])

    return {
        "ram_total_mb": round(memory["MemTotal"] / 1024, 2),
        "ram_available_mb": round(memory["MemAvailable"] / 1024, 2),
        "disk_total_gb": round(disk.total / (1024 ** 3), 2),
        "disk_free_gb": round(disk.free / (1024 ** 3), 2),
        "uptime_hours": round(uptime / 3600, 2)
    }


# Bedrock tool definitions

AGENT_TOOLS = [
    {
        "toolSpec": {
            "name": "calculator",
            "description": "Perform mathematical calculations.",
            "inputSchema": {
                "json": {
                    "type": "object",
                    "properties": {
                        "expression": {
                            "type": "string",
                            "description": "Mathematical expression"
                        }
                    },
                    "required": ["expression"]
                }
            }
        }
    },
    {
        "toolSpec": {
            "name": "server_monitor",
            "description": "Check server RAM, disk space and uptime.",
            "inputSchema": {
                "json": {
                    "type": "object",
                    "properties": {},
                    "required": []
                }
            }
        }
    }
]


def execute_tool(name, inputs):
    if name == "calculator":
        return calculate(inputs["expression"])

    if name == "server_monitor":
        return server_monitor()

    raise ValueError("Unknown tool")
