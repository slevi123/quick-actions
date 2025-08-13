# Common
APP_NAME = "quick_actions"

# Config Processing
EXEC_PREFIX = "exec"
PREFIX_SCOPES = ("env", "display_prefix")

# Launcher Configuration
DEFAULT_LAUNCHER_COMMAND = "wofi --prompt='{prompt}' --dmenu --width=70% --height=60%"

# Launcher Formatting
DEFAULT_PROMPT = "wofi --prompt='{prompt}' --dmenu --width=70% --height=60%"

DEFAULT_PANDOC_ID_STYLE = '<span color="gray">{id}</span>'
DEFAULT_PANDOC_PREFIX_STYLE = (
    '<sup><b>{prefix}</b><span color="#7a251f">☐☐☐☐</span></sup>'
)

DEFAULT_PANDOC_TAG_STYLE = '<span color="gray" style="oblique"><sub>{tag}</sub></span>'
DEFAULT_PANDOC_TAG_SEPARATOR = " "

DEFAULT_MENU_PROMPT = "Quick Menu"
