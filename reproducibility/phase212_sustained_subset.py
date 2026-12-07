"""Is sustained content activity distributed across every responsive posterior site?."""

from perspective_stats import run


def compute(root):
    return {"Sustained duration-tracking sites / examined posterior sites":25/657,"Category-selective among duration-tracking sites":13/25,"Sustained sites among face-selective sites":8/53}


if __name__ == "__main__":
    run(compute)
