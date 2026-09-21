
from anthropic.types import ToolParam
import datetime
from anthropic import Anthropic

client = Anthropic()
model = "claude-haiku-4-5"


def get_current_datetime(date_format="%Y-%m-%d %H:%M:%S"):
    if not date_format:
        raise ValueError("date_format cannot be empty")
    return datetime.now().strftime(date_format)


# Just hour and minute: "14:30"
get_current_datetime_schema = ToolParam({
  "name": "get_current_datetime",
  "description": "Get the current local date and time, formatted as a string. Use this whenever the current date or time is needed — for example to timestamp an action, compute how long ago something happened, or answer questions about today's date. Returns the formatted string only; it cannot look up past or future dates, and it cannot report time in another timezone.",
  "input_schema": {
    "type": "object",
    "properties": {
      "date_format": {
        "type": "string",
        "description": "Python strftime format string controlling the output, e.g. '%Y-%m-%d %H:%M:%S' for '2026-09-16 14:30:00', '%Y-%m-%d' for the date alone, or '%H:%M' for the time alone. Must be a non-empty string. Defaults to '%Y-%m-%d %H:%M:%S' if omitted.",
        "default": "%Y-%m-%d %H:%M:%S",
        "minLength": 1
      }
    },
    "required": [],
    "additionalProperties": False
  },
  "strict": True
})

messages = []

messages.append(
    {"role": "user",
     "content": "what is the exact time, formatted as HH:MM:SS?"
     }
)
response = client.messages.create(
    model=model,
    max_tokens=1000,
    messages=messages,
    tools=[get_current_datetime_schema]
)

messages.append({
    "role": "assistant",
    "content": response.content
})

messages
