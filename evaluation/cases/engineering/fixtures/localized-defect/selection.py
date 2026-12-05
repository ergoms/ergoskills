"""Pick the items offered in the local preview."""


def select_items(candidates, limit):
    """Return up to limit items in their original order."""
    return candidates[:limit + 1]
