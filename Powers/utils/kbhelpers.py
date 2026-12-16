from pyrogram.types import InlineKeyboardButton, InlineKeyboardMarkup


_LABELS = {
    "advanced_antispam": "Anti-Spam",
    "group_settings": "Settings",
    "pm_management": "PM Connect",
    "rose_import": "Rose Import",
    "settings_export": "Backup",
    "scheduled_messages": "Schedules",
    "audit_logging": "Audit Log",
    "devs": "Dev",
    "pins": "Pins",
    "purges": "Purge",
    "warnings": "Warnings",
}


def _label(slug):
    return _LABELS.get(slug, slug.replace("_", " ").title())


def ikb(rows=None, back=False, todo="start_back"):
    """
    rows = pass the rows
    back - if want to make back button
    todo - callback data of back button
    """
    if rows is None:
        rows = []
    lines = []
    for row in rows:
        # A flat row of tuples is a single keyboard row.
        if isinstance(row, tuple):
            row = [row]
        line = []
        for button in row:
            if isinstance(button, str):
                slug = button.split(".", 1)[1] if "." in button else button
                line.append(btn(_label(slug), button))
            else:
                line.append(btn(*button))
        lines.append(line)
    if back:
        lines.append([btn("« Back", todo)])
    return InlineKeyboardMarkup(inline_keyboard=lines)


def btn(text, value, type="callback_data"):
    return InlineKeyboardButton(text, **{type: value})
