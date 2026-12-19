from flask import Flask, jsonify, request
from agent_tools import AGENT_TOOLS, execute_tool
from dotenv import load_dotenv
import pymysql
import boto3
import os

load_dotenv()

app = Flask(__name__)

bedrock = boto3.client(
    "bedrock-runtime",
    region_name="ap-southeast-2"
)

MODEL_ID = "amazon.nova-lite-v1:0"


def get_db_connection():
    return pymysql.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
        cursorclass=pymysql.cursors.DictCursor
    )


@app.route("/")
def home():
    return "<h1>Agentic AI System</h1><p>Application is running successfully.</p>"


@app.route("/health")
def health():
    return jsonify(status="ok", service="agentic-ai")


@app.route("/agent", methods=["POST"])
def agent():
    data = request.get_json(silent=True) or {}
    user_request = data.get("user_request")

    if not user_request:
        return jsonify(error="user_request is required"), 400

    try:
        messages = [
            {
                "role": "user",
                "content": [{"text": user_request}]
            }
        ]

        task_result = ""

        for _ in range(5):
            response = bedrock.converse(
                modelId=MODEL_ID,
                messages=messages,
                inferenceConfig={
                    "maxTokens": 500,
                    "temperature": 0.2
                },
                toolConfig={"tools": AGENT_TOOLS}
            )

            assistant_message = response["output"]["message"]
            messages.append(assistant_message)

            if response.get("stopReason") != "tool_use":
                task_result = "\n".join(
                    block["text"]
                    for block in assistant_message["content"]
                    if "text" in block
                )
                break

            tool_results = []

            for block in assistant_message["content"]:
                if "toolUse" in block:
                    tool_use = block["toolUse"]

                    try:
                        result = execute_tool(
                            tool_use["name"],
                            tool_use["input"]
                        )
                    except Exception as tool_error:
                        result = {"error": str(tool_error)}

                    tool_results.append({
                        "toolResult": {
                            "toolUseId": tool_use["toolUseId"],
                            "content": [{"json": result}]
                        }
                    })

            if not tool_results:
                raise RuntimeError("No valid tool calls received")

            messages.append({
                "role": "user",
                "content": tool_results
            })
        else:
            raise RuntimeError("Agent exceeded maximum tool calls")

    except Exception:
        app.logger.exception("Amazon Nova Lite request failed")
        return jsonify(error="AI model request failed"), 502

    try:
        connection = get_db_connection()
        try:
            with connection.cursor() as cursor:
                sql = """
                INSERT INTO agent_history (user_request, task_result)
                VALUES (%s, %s)
                """
                cursor.execute(sql, (user_request, task_result))
                record_id = cursor.lastrowid
            connection.commit()
        finally:
            connection.close()

        return jsonify(
            status="success",
            message="AI response generated and saved successfully",
            id=record_id,
            task_result=task_result
        ), 201

    except Exception:
        app.logger.exception("Database operation failed")
        return jsonify(error="Database operation failed"), 500


@app.route("/history", methods=["GET"])
def history():
    try:
        connection = get_db_connection()
        try:
            with connection.cursor() as cursor:
                cursor.execute(
                    "SELECT * FROM agent_history ORDER BY id DESC LIMIT 20"
                )
                records = cursor.fetchall()
        finally:
            connection.close()

        return jsonify(records)

    except Exception:
        app.logger.exception("Database operation failed")
        return jsonify(error="Database operation failed"), 500


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
