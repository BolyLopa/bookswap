# === Stage 81: Обработка ошибок верхнего уровня ===
# Project: BookSwap
def handle_bookswap_error(context, error):
    """Map a raised exception to a friendly message and exit code."""
    if isinstance(error, KeyError):
        message = f"Book not found: {error!r}. Check the shelf or try again later."
        exit_code = 3
    elif isinstance(error, ValueError):
        message = f"Invalid request: {error}. Please provide correct details."
        exit_code = 4
    elif isinstance(error, PermissionError):
        message = f"You are not allowed to do that. Only the book owner can act now."
        exit_code = 5
    elif isinstance(error, TimeoutError):
        message = f"Swap deadline has passed. This request is no longer valid."
        exit_code = 6
    elif isinstance(error, RuntimeError):
        message = f"Something went wrong on our side: {error}"
        exit_code = 7
    else:
        message = f"Unexpected error: {error}"
        exit_code = 1

    print(f"[BookSwap] {message}")
    return exit_code


def run_with_top_level_handling(context, handler):
    """Run the application handler and translate any failure to a message."""
    try:
        handler(context)
        return 0
    except Exception as error:
        return handle_bookswap_error(context, error)
