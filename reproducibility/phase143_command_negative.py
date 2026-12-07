"""How informative is a negative brain-based command test?."""

from perspective_stats import run


def compute(root):
    overt,detected=112,43
    return {"Observable responders with negative task test":overt-detected,"Fraction negative among observable responders":(overt-detected)/overt,
            "Fraction positive among observable responders":detected/overt,"Participants identified by either route":overt+60,"Entire paired clinical sample":overt+241}


if __name__ == "__main__":
    run(compute)
