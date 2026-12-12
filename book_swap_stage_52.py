# === Stage 52: Настройки из окружения ===
# Project: BookSwap
import os

PROJECT_PREFIX = "BOOKSWAP"


def _normalize(raw):
    value = os.environ.get(raw)
    if value is None or value == "":
        return None
    return value


def load_settings(prefix=PROJECT_PREFIX):
    settings = {}

    name = _normalize(f"{prefix}_NAME")
    if name is not None:
        settings["name"] = name

    port = _normalize(f"{prefix}_PORT")
    if port is not None:
        try:
            port_int = int(port)
            if 1 <= port_int <= 65535:
                settings["port"] = port_int
        except ValueError:
            pass

    max_shelves = _normalize(f"{prefix}_MAX_SHELVES")
    if max_shelves is not None:
        try:
            shelves_int = int(max_shelves)
            if shelves_int >= 0:
                settings["max_shelves"] = shelves_int
        except ValueError:
            pass

    max_applications = _normalize(f"{prefix}_MAX_APPLICATIONS")
    if max_applications is not None:
        try:
            applications_int = int(max_applications)
            if applications_int >= 0:
                settings["max_applications"] = applications_int
        except ValueError:
            pass

    return settings


def build_env_variables():
    variables = {}
    variables[f"{PROJECT_PREFIX}_NAME"] = "BookSwap"
    variables[f"{PROJECT_PREFIX}_PORT"] = "8080"
    variables[f"{PROJECT_PREFIX}_MAX_SHELVES"] = "100"
    variables[f"{PROJECT_PREFIX}_MAX_APPLICATIONS"] = "50"
    return variables


def save_example_env(path="settings.env"):
    lines = ["# BookSwap example environment variables"]
    lines.append(f"{PROJECT_PREFIX}_NAME=BookSwap")
    lines.append(f"{PROJECT_PREFIX}_PORT=8080")
    lines.append(f"{PROJECT_PREFIX}_MAX_SHELVES=100")
    lines.append(f"{PROJECT_PREFIX}_MAX_APPLICATIONS=50")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines) + "\n")
    return path
