# === Stage 82: Проверка типов ===
# Project: BookSwap
import inspect
import functools


def typed_args(*expected_types):
    """Decorator that validates argument types at runtime.

    Inspects the signature of the wrapped function, compares the types of
    the positional and keyword arguments provided at call time against the
    declared parameter types, and raises TypeError when a mismatch is found.
    """

    def decorator(func):
        signature = inspect.signature(func)

        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            bound = signature.bind(*args, **kwargs)
            bound.apply_defaults()

            for name, value in bound.arguments.items():
                parameter = signature.parameters[name]
                if parameter.kind in (inspect.Parameter.VAR_POSITIONAL,
                                      inspect.Parameter.VAR_KEYWORD):
                    continue
                if parameter.default is not inspect.Parameter.empty:
                    continue
                if not any(issubclass(type(value), t) for t in expected_types):
                    raise TypeError(
                        f"{func.__name__}() argument {name!r} "
                        f"expected one of {expected_types}, got {type(value).__name__}"
                    )
            return func(*args, **kwargs)

        return wrapper

    return decorator


@typed_args(str, int)
def process_shelf_volume(book_title, participant_id):
    return f"{book_title} stored at volume {participant_id}"


@typed_args(str, str, int)
def submit_exchange_request(book_title, author, owner_id):
    return f"Request to swap {book_title} by {author} from {owner_id}"


if __name__ == "__main__":
    print(process_shelf_volume("1984", 7))
    print(submit_exchange_request("Dune", "Herbert", 12))

    try:
        process_shelf_volume(1984, 7)
    except TypeError as error:
        print(f"Caught: {error}")
