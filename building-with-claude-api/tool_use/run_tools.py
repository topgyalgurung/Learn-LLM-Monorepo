import json

from helper import add_user_message, add_assistant_message
from tool_function import get_current_datetime, add_duration_to_datetime, set_reminder, get_text_edit_schema
from tools_schema import  add_duration_to_datetime_schema, set_reminder_schema, get_current_datetime_schema
from TextEditorTool import TextEditorTool

from helper import chat, text_from_message

text_editor_tool = TextEditorTool()

# scalable tool routing maps tool names to their implementations
def run_tool(tool_name, tool_input):
    if tool_name == "get_current_datetime":
        return get_current_datetime(**tool_input)
    elif tool_name == "add_duration_to_datetime":
        return add_duration_to_datetime(**tool_input)
    elif tool_name == "set_reminder":
        return set_reminder(**tool_input)
    elif tool_name == "str_replace_editor":
            command = tool_input["command"]
            if command == "view":
                return text_editor_tool.view(
                    tool_input["path"], tool_input.get("view_range")
                )
            elif command == "str_replace":
                return text_editor_tool.str_replace(
                    tool_input["path"], tool_input["old_str"], tool_input["new_str"]
                )
            elif command == "create":
                return text_editor_tool.create(tool_input["path"], tool_input["file_text"])
            elif command == "insert":
                return text_editor_tool.insert(
                    tool_input["path"],
                    tool_input["insert_line"],
                    tool_input["new_str"],
                )
            elif command == "undo_edit":
                return text_editor_tool.undo_edit(tool_input["path"])
            else:
                raise Exception(f"Unknown text editor command: {command}")
    else:
        raise Exception(f"Unknown tool name: {tool_name}")


def run_tools(message):
    tool_requests = [block for block in message.content if block.type == "tool_use"]
    tool_result_blocks = []

    for tool_request in tool_requests:
        try:
            tool_output = run_tool(tool_request.name, tool_request.input)
            tool_result_block = {
                "type": "tool_result",
                "tool_use_id": tool_request.id,
                "content": json.dumps(tool_output),
                "is_error": False,
            }
        except Exception as e:
            tool_result_block = {
                "type": "tool_result",
                "tool_use_id": tool_request.id,
                "content": f"Error: {e}",
                "is_error": True,
            }

        tool_result_blocks.append(tool_result_block)

    return tool_result_blocks

def run_conversation(messages):
    while True:
        response = chat(
            messages,
            tools=[
                get_current_datetime_schema,
                add_duration_to_datetime_schema,
                set_reminder_schema,
                get_text_edit_schema("claude-3-5-sonnet"),
            ],
            # fine_grained=True
        )

        add_assistant_message(messages, response)
        print(text_from_message(response))

        if response.stop_reason != "tool_use":
            break

        tool_results = run_tools(response)
        add_user_message(messages, tool_results)

    return messages