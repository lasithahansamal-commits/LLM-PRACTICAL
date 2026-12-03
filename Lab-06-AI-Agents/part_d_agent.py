import sqlite3
from datetime import datetime
from pathlib import Path
import platform
import psutil

import subprocess #open windows applications
import time       #introsuce delays during execution  
import pyautogui  #automate keyboard and mouse actions
import pygetwindow as gw #find and activate applications windows

from langchain_ollama import ChatOllama
from langchain_core.tools import tool #lang chain tools
from langchain_core.messages import (
    SystemMessage,  #provide instructions to the agent
    HumanMessage, #use queries
    ToolMessage #retruns tools executio results
)

from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma

from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from datetime import timezone


# Load embedding model
embeddings = OllamaEmbeddings(
    model="qwen3-embedding:0.6b"
)

# 1. Initialize LLM
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)


# 2. Define desktop calculator tool
@tool
def open_calculator(expression: str) -> str:
    """Open Windows Calculator and enter a mathematical expression."""

    allowed = set("0123456789+-*/(). ")

    if not expression or not all(c in allowed for c in expression):
        return "Invalid mathematical expression."

    print("\n[EXECUTING] Opening Windows Calculator...")

    subprocess.Popen("calc.exe")
    time.sleep(5)

    windows = gw.getWindowsWithTitle("Calculator")

    if not windows:
        return "Calculator window not found."

    window = windows[0]

    window.restore()
    window.activate()

    time.sleep(2)

    pyautogui.click(
        window.left + 150,
        window.top + 100
    )

    pyautogui.write(expression, interval=0.3)
    pyautogui.press("enter")

    time.sleep(1)

    print("[SUCCESS] Expression entered into Calculator.")

    return f"Entered {expression} into Windows Calculator."


@tool
def get_date_time() -> str:
    """Get the current date and time."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


@tool
def open_notepad(text: str) -> str:
    """Open Notepad and write the supplied text."""
    subprocess.Popen("notepad.exe")
    time.sleep(3)
    windows = gw.getWindowsWithTitle("Notepad")
    if not windows:
        return "Notepad window not found."
    windows[0].activate()
    pyautogui.write(text, interval=0.05)
    return "Text entered into Notepad."


WORKSPACE = Path(__file__).resolve().parent / "agent_files"
WORKSPACE.mkdir(exist_ok=True)


@tool
def search_files(pattern: str) -> str:
    """Search for files in the agent workspace."""
    if "/" in pattern or "\\" in pattern or ".." in pattern:
        return "Use a filename pattern such as *.pdf."
    files = [
        p.name for p in WORKSPACE.glob(pattern)
        if p.is_file()
    ]
    return "\n".join(files) or "No files found."


@tool
def create_file(filename: str, content: str) -> str:
    """Create a new text file in the agent workspace."""
    if Path(filename).name != filename:
        return "Invalid filename."
    if not filename.lower().endswith(".txt"):
        return "Only text files are supported."
    path = WORKSPACE / filename
    try:
        with path.open("x", encoding="utf-8") as file:
            file.write(content)
        return f"File created: {path}"
    except FileExistsError:
        return "File already exists."


@tool
def get_system_info() -> str:
    """Get computer operating system, CPU and RAM information."""
    return (
        f"OS: {platform.system()}\n"
        f"Processor: {platform.processor()}\n"
        f"CPU cores: {psutil.cpu_count()}\n"
        f"RAM: {psutil.virtual_memory().total / 1024**3:.2f} GB"
    )

# SQLite long-term memory
MEMORY_DB = Path(__file__).resolve().parent / "memory.db"

def init_memory():
    with sqlite3.connect(MEMORY_DB) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS memories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                information TEXT NOT NULL
            )
        """)

init_memory()


@tool
def save_memory(information: str) -> str:
    """Save information explicitly requested by the user."""
    with sqlite3.connect(MEMORY_DB) as conn:
        conn.execute(
            "INSERT INTO memories (information) VALUES (?)",
            (information,)
        )
    return "Information saved successfully."


@tool
def search_memory(keyword: str) -> str:
    """Search previously saved information."""
    with sqlite3.connect(MEMORY_DB) as conn:
        rows = conn.execute(
            "SELECT information FROM memories WHERE information LIKE ?",
            (f"%{keyword}%",)
        ).fetchall()

    return "\n".join(row[0] for row in rows) or "No matching memories found."


# RAG Search Tool
@tool
def search_university(query: str) -> str:
    """Search the university knowledge base for academic information."""

    db_path = Path(__file__).resolve().parent.parent / "Lab-05-RAG-Pipeline" / "chroma_db"

    if not db_path.exists():
        return "University knowledge base not found."

    vectorstore = Chroma(
        collection_name="university_knowledge",
        embedding_function=embeddings,
        persist_directory=str(db_path)
    )

    results = vectorstore.similarity_search(query, k=3)

    if not results:
        return "No relevant information found."

    return "\n\n".join(
        f"Source: {doc.metadata.get('filename', 'Unknown')}\n"
        f"Page: {doc.metadata.get('page', 0) + 1}\n"
        f"{doc.page_content}"
        for doc in results
    )

# Google Calendar Integration

SCOPES = [
    "https://www.googleapis.com/auth/calendar.readonly"
]

BASE_DIR = Path(__file__).resolve().parent.parent


def get_calendar_service():

    creds = None
    token_path = BASE_DIR / "token.json"

    if token_path.exists():
        creds = Credentials.from_authorized_user_file(
            str(token_path), SCOPES
        )

    if not creds or not creds.valid:

        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())

        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                str(BASE_DIR / "credentials.json"),
                SCOPES
            )

            creds = flow.run_local_server(port=0)

        token_path.write_text(
            creds.to_json(),
            encoding="utf-8"
        )

    return build("calendar", "v3", credentials=creds)


@tool
def get_calendar_events() -> str:
    """Get the next 10 upcoming Google Calendar events."""

    try:
        service = get_calendar_service()

        now = datetime.now(timezone.utc).isoformat()

        result = service.events().list(
            calendarId="primary",
            timeMin=now,
            maxResults=10,
            singleEvents=True,
            orderBy="startTime"
        ).execute()

        events = result.get("items", [])

        if not events:
            return "No upcoming calendar events found."

        output = []

        for event in events:

            start = event["start"].get(
                "dateTime",
                event["start"].get("date")
            )

            title = event.get("summary", "Untitled event")

            output.append(f"{start} - {title}")

        return "\n".join(output)

    except Exception as e:
        return f"Calendar error: {e}"

# 3. Register tool

tools = [
    open_calculator,
    get_date_time,
    open_notepad,
    search_files,
    create_file,
    get_system_info,
    save_memory,
    search_memory,
    search_university,
    get_calendar_events
]

tool_map = {
    tool.name: tool for tool in tools
}

agent = llm.bind_tools(tools)


# 4. Agent execution
conversation_history = []
def run_agent(question):

    messages = [
        SystemMessage(
            content="""You are a desktop AI agent.

Use tools only when necessary.
For normal conversations, answer directly.
Use conversation history to remember previous messages.
Do not call get_date_time unless the user asks for the date or time.
If the user's name is in conversation history, answer directly without using a tool.

For calculations, use open_calculator.
For date and time, use get_date_time.
For Notepad, use open_notepad.
For file searches, use search_files.
For file creation, use create_file.
For system information, use get_system_info.

Do not invent tool results.
Use save_memory when the user explicitly asks to remember information.
Always check conversation history first.
If the answer is in conversation history, answer directly without calling any tool.
Only use search_memory when the information is not available in conversation history.
If search_memory returns no results, do not ignore conversation history.
Do not invent memories.

For university and academic questions, use search_university.
Answer using the retrieved university documents and include sources.
If the retrieved information is insufficient, say so.
For upcoming calendar events, use get_calendar_events.
Do not invent calendar events.
Report errors clearly.
        
            """
        ),
 *conversation_history,
HumanMessage(content=question)
    ]

    while True:

        response = agent.invoke(messages)

        messages.append(response)

        if response.tool_calls:

            for call in response.tool_calls:

                print("\n[TOOL SELECTED]", call["name"])
                print("[TOOL ARGUMENTS]", call["args"])

                selected_tool = tool_map[call["name"]]

                result = selected_tool.invoke(call["args"])

                print("[TOOL RESULT]", result)
                if call["name"] in ["get_calendar_events", "save_memory", "search_memory"]:
                    return str(result)

                messages.append(
                    ToolMessage(
                        content=str(result),
                        tool_call_id=call["id"]
                    )
                )

        
        else:
            conversation_history.append(HumanMessage(content=question))
            conversation_history.append(response)
            return response.content

            


# 5. Chat interface

print("\n===================================")
print(" STUDENT AI AGENT WITH MEMORY")
print("===================================")

while True:

    question = input("\nYou: ")

    if question.lower() in ["exit", "quit"]:
        break

    answer = run_agent(question)

    print("\nAgent:", answer)



