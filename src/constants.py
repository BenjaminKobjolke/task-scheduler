"""Constants used throughout the task-scheduler application."""


class Paths:
    """File and directory path constants."""

    VENV_DIR = "venv"
    SCRIPTS_DIR = "Scripts"
    ACTIVATE_SCRIPT = "activate"
    PYTHON_EXE = "python.exe"
    DATA_DIR = "data"
    LOCK_FILE = "scheduler.lock"
    SHUTDOWN_REQUEST = "shutdown.request"
    LOGS_DIR = "logs"
    LOG_FILE_PREFIX_SCHEDULER = "scheduler"
    LOG_FILE_PREFIX_BOT = "bot"
    PYPROJECT_TOML = "pyproject.toml"
    UV_LOCK = "uv.lock"
    BAT_EXTENSION = ".bat"
    PS1_EXTENSION = ".ps1"
    POWERSHELL_EXE = "powershell.exe"
    POWERSHELL_ARGS = ("-ExecutionPolicy", "Bypass", "-File")
    INIT_PY = "__init__.py"
    MAIN_PY = "__main__.py"
    PACKAGE_MAIN_MODULE = "main.py"


class Database:
    """Database table and column name constants."""

    TABLE_TASKS = "tasks"
    TABLE_HISTORY = "task_history"
    COL_ID = "id"
    COL_NAME = "name"
    COL_SCRIPT_PATH = "script_path"
    COL_ARGUMENTS = "arguments"
    COL_INTERVAL = "interval"
    COL_TASK_TYPE = "task_type"
    COL_COMMAND = "command"
    COL_TASK_ID = "task_id"
    COL_EXECUTION_TIME = "execution_time"
    COL_SUCCESS = "success"
    COL_START_TIME = "start_time"
    COL_LAUNCH_NEW_PROCESS = "launch_new_process"
    COL_DAYS_OF_MONTH = "days_of_month"


class Config:
    """Configuration section and key constants."""

    # Logging section
    SECTION_LOGGING = "Logging"
    KEY_LEVEL = "level"
    KEY_DETAILED_ARGS = "detailed_args_logging"
    KEY_CONSOLE_LOGGING = "console_logging"
    DEFAULT_LEVEL = "INFO"
    DEFAULT_DETAILED = "false"
    DEFAULT_CONSOLE_LOGGING = "false"

    # StatusPage section
    SECTION_STATUS_PAGE = "StatusPage"
    KEY_OUTPUT_TYPE = "output_type"
    KEY_OUTPUT_PATH = "output_path"
    KEY_PHP_PASSWORD = "php_password"
    KEY_PHP_LOGIN_LIBRARY_PATH = "php_login_library_path"
    DEFAULT_OUTPUT_TYPE = "html"
    DEFAULT_OUTPUT_PATH = "web"
    DEFAULT_PHP_PASSWORD = "changeme"
    DEFAULT_PHP_LOGIN_LIBRARY_PATH = ""

    # FTP section
    SECTION_FTP = "FTP"
    KEY_FTP_ENABLED = "enabled"
    KEY_FTP_HOST = "host"
    KEY_FTP_PORT = "port"
    KEY_FTP_USERNAME = "username"
    KEY_FTP_PASSWORD = "password"
    KEY_FTP_REMOTE_PATH = "remote_path"
    KEY_FTP_PASSIVE_MODE = "passive_mode"
    KEY_FTP_TIMEOUT = "timeout"
    KEY_FTP_SYNC_INTERVAL = "sync_interval"
    DEFAULT_FTP_ENABLED = "false"
    DEFAULT_FTP_HOST = ""
    DEFAULT_FTP_PORT = "21"
    DEFAULT_FTP_USERNAME = ""
    DEFAULT_FTP_PASSWORD = ""
    DEFAULT_FTP_REMOTE_PATH = "/"
    DEFAULT_FTP_PASSIVE_MODE = "true"
    DEFAULT_FTP_TIMEOUT = "30"
    DEFAULT_FTP_SYNC_INTERVAL = "5"


class TaskTypes:
    """Task type constants."""

    SCRIPT = "script"
    UV_COMMAND = "uv_command"


class Bot:
    """Bot configuration constants."""

    SECTION = "Bot"
    KEY_TYPE = "type"
    KEY_ALLOW_ADD = "allow_add"
    KEY_ALLOW_EDIT = "allow_edit"
    KEY_ALLOW_DELETE = "allow_delete"
    TYPE_NONE = "none"
    TYPE_TELEGRAM = "telegram"
    TYPE_XMPP = "xmpp"
    DEFAULT_TYPE = TYPE_NONE
    DEFAULT_ALLOW_ADD = "true"
    DEFAULT_ALLOW_EDIT = "true"
    DEFAULT_ALLOW_DELETE = "true"
    HEALTH_CHECK_INTERVAL_SECONDS = 30
    MAX_RECONNECT_ATTEMPTS = 5
    EXHAUSTED_RETRY_INTERVAL_SECONDS = 1800
    RECONNECT_DELAY_SECONDS = 10


class Discovery:
    """Constants for entry point discovery."""

    ROOT_ENTRY_FILES = ("main.py", "app.py", "run.py", "cli.py")
    EXCLUDED_DIRS = {"tests", "test", "__pycache__"}
    DESC_PROJECT_MODULE = "project module (from pyproject.toml name)"
    DESC_ROOT_FILE = "found in project root"
    DESC_MAIN_MODULE = "package with __main__.py"
    DESC_PACKAGE_MAIN_MODULE = "package main module (<pkg>/main.py)"
    DESC_DECLARED_MAIN_MODULE = "declared package with __main__.py"
    DESC_DECLARED_PACKAGE_MAIN = "declared package main module"


class Interactive:
    """Interactive script communication protocol constants."""

    DEFAULT_TIMEOUT = 300
    MARKER_FIELD = "_interactive"
    SECTION = "Interactive"
    KEY_TIMEOUT = "timeout"
    ENV_MARKER = "INTERACTIVE"


class Messages:
    """User-facing message strings."""

    ALREADY_RUNNING = (
        "Scheduler already running (another instance holds the lock)."
    )
    NO_INSTANCE_RUNNING = "No running scheduler instance found."
    SHUTDOWN_SENT = "Shutdown requested. Waiting for scheduler to stop..."
    SHUTDOWN_CONFIRMED = "Scheduler stopped."
    SHUTDOWN_TIMEOUT = "Scheduler did not stop within {seconds}s."
    RESTART_PROMPT = (
        "Scheduler already running. Shut it down and start a new instance? (y/N): "
    )
    RESTART_ABORTED = "Aborted. Existing scheduler left running."
    TAKEOVER_STOPPING = "Stopping the running instance..."
    TAKEOVER_STOPPED = "Previous instance stopped."
    STARTING_INSTANCE = "Starting new scheduler instance..."
    RUN_NAME_MATCHES = "Matching tasks:"
    RUN_NAME_CHOICE = "{position}. {name} (ID: {task_id})"
    RUN_NAME_NO_MATCHES = "No tasks found matching '{filter_term}'."
    RUN_NAME_PROMPT = "Select task [1-{count}]: "
    RUN_NAME_INVALID_SELECTION = "Please enter a number between 1 and {count}."
    SCRIPT_FILES_FOUND = "\nNot a uv project. Found runnable script files:"
    SCRIPT_FILE_CHOICE = "  {position}. {name}"
    SCRIPT_FILE_PROMPT = "Select script [1-{count}], or Enter to type another path: "
    SCRIPT_FILE_INVALID_SELECTION = "Error: Please enter a number between 1 and {count}."
    DIR_NOT_RUNNABLE = (
        "Error: {path} is not a uv project (needs pyproject.toml + uv.lock) "
        "and has no .bat or .ps1 files.\n"
        "Enter a .py, .bat or .ps1 file path, or a uv project directory."
    )
    DAYS_OF_MONTH_HELP = (
        "\nDays of month (optional): run once on these days at the start time.\n"
        "  3       = on the 3rd\n"
        "  3,4,5   = on the 3rd, 4th and 5th\n"
        "  3-5     = same as 3,4,5\n"
        "  Enter   = no, use an interval instead"
    )
    DAYS_OF_MONTH_PROMPT = "Days of month"
    DAYS_OF_MONTH_KEEP = (
        " (Enter = keep '{days}', - = clear and pick an interval; "
        "interval 0 = manual only)"
    )


class Defaults:
    """Default values used throughout the application."""

    HISTORY_LIMIT = 10
    MISFIRE_GRACE_TIME = 60
    MIN_INTERVAL = 0
    MANUAL_ONLY_LABEL = "manual only"
    DAYS_DEFAULT_START_TIME = "00:00"  # run time for days-of-month tasks without start_time
    DAYS_STORED_INTERVAL = 1440  # interval stored for days-of-month tasks (not used for timing)
    DAYS_MISFIRE_GRACE_TIME = 3600
    RELOAD_INTERVAL = 60  # seconds between database checks for hot-reload
    SHUTDOWN_WAIT_SECONDS = 30  # max wait for a running instance to stop
    SHUTDOWN_POLL_SECONDS = 0.5  # poll interval while waiting for stop
