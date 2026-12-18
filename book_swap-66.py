# === Stage 66: Постраничная навигация ===
# Project: BookSwap
def paginate(items, page_size, current_page):
    """Return the slice of items for the given page.

    Args:
        items: iterable of records.
        page_size: number of records per page.
        current_page: 1-based page number.

    Returns:
        A list containing the records for current_page.
    """
    if page_size <= 0:
        raise ValueError("page_size must be a positive integer")
    if current_page < 1:
        raise ValueError("current_page must be >= 1")
    total = list(items)
    last_page = (len(total) + page_size - 1) // page_size
    if current_page > last_page:
        return []
    start = (current_page - 1) * page_size
    return total[start:start + page_size]


def paginate_meta(items, page_size, current_page):
    """Return a dict describing the pagination state.

    Args:
        items: iterable of records.
        page_size: number of records per page.
        current_page: 1-based page number.

    Returns:
        Dict with keys 'current_page', 'page_size', 'total_pages',
        'has_next', 'has_prev'.
    """
    total = list(items)
    last_page = (len(total) + page_size - 1) // page_size
    if last_page == 0:
        return {
            "current_page": 1,
            "page_size": page_size,
            "total_pages": 1,
            "has_next": False,
            "has_prev": False,
        }
    if current_page > last_page:
        current_page = last_page
    return {
        "current_page": current_page,
        "page_size": page_size,
        "total_pages": last_page,
        "has_next": current_page < last_page,
        "has_prev": current_page > 1,
    }


def render_page_controls(meta):
    """Render a compact text block of pagination controls.

    Args:
        meta: dict produced by paginate_meta.

    Returns:
        A formatted string suitable for terminal display.
    """
    if not meta["has_prev"]:
        return "[ Prev ]    Page {current_page} of {total_pages}    [ Next ]".format(**meta)
    if not meta["has_next"]:
        return "[ Prev ]    Page {current_page} of {total_pages}".format(**meta)
    return "[ Prev ]    Page {current_page} of {total_pages}    [ Next ]".format(**meta)
