# === Stage 53: Журнал действий ===
# Project: BookSwap
import logging
from datetime import datetime


def configure_logger(name, log_dir=None, level=logging.INFO):
    """
    Configure a logger named 'name' with a FileHandler and a
    StreamHandler. Returns the configured logger instance.

    When log_dir is provided, records are written to log_dir/name.log;
    otherwise they go to stderr only.
    """
    logger = logging.getLogger(name)
    logger.setLevel(level)

    fmt = logging.Formatter(
        "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    stream_handler = logging.StreamHandler()
    stream_handler.setLevel(level)
    stream_handler.setFormatter(fmt)
    logger.addHandler(stream_handler)

    if log_dir:
        try:
            os.makedirs(log_dir, exist_ok=True)
            file_handler = logging.FileHandler(os.path.join(log_dir, name + ".log"))
            file_handler.setLevel(level)
            file_handler.setFormatter(fmt)
            logger.addHandler(file_handler)
        except OSError:
            pass

    logger.propagate = False
    return logger


def log_action(logger, action_type, actor, target=None, details=None):
    """
    Emit a structured action record through the given logger.

    action_type: short string describing the operation, e.g. 'SWAP_REQUEST'.
    actor: identifier of the participant performing the action.
    target: optional identifier of the book or shelf involved.
    details: optional dict with extra context.
    """
    message = "{type} by {actor}".format(type=action_type, actor=actor)
    if target is not None:
        message += " for {target}".format(target=target)
    if details:
        message += " details={}".format(details)
    logger.info(message)
    return True


def init_app_logger(name="booksnap", log_dir=None, level=logging.INFO):
    """
    Convenience wrapper that configures a logger for the BookSwap
    application and returns it.
    """
    return configure_logger(name, log_dir=log_dir, level=level)
