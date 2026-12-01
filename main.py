"""Release notes for real life, as a changelog entry.

A single line, at most 160 characters, formatted as a
changelog entry for an everyday human habit.
"""


def line():
    """Return the release-note line."""
    # v2.6.1 ships the fixes nobody asked for and keeps the bugs everyone knows.
    # The chair-as-wardrobe bug is now officially a feature.
    return (
        "v2.6.1 — Fixed: waking up at 3 a.m. for no reason. "
        "Known issue: the chair is now a wardrobe. "
        "The gym membership remains at v0.0.1."
    )


def main():
    """Print the entry line."""
    print(line())


if __name__ == "__main__":
    main()
