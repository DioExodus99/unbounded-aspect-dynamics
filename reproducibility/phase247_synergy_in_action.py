"""Is consciousness synergy in action?."""
from phase181_sedation_interaction import compute as state
from phase188_dream_product import compute as dream
from phase236_matched_voice_exemplar import compute as speech
from perspective_stats import run


def compute(root):
    a=state(root)["Gain from product beyond both main effects"]["estimate"]
    b=dream(root)["Interaction gain"]["estimate"]
    v=speech(root)
    return {"Direct DNE left, state prediction Brier gain":a,"Direct DNE right, recalled dream detail Brier gain":b,
            "Encoded right coordinate, 2 raised to dream gain":2**b,"Talker 1 matched-token report difference":v["Talker 1 exemplar-matched ga-minus-ba effect"]["estimate"],"Talker 2 matched-token report difference":v["Talker 2 exemplar-matched ga-minus-ba effect"]["estimate"]}


if __name__ == "__main__":
    run(compute)
