"""Calculate conditional performance bounds and check what the joint observations identify."""
import json
from pathlib import Path


def minimum_fraction(accuracy, ceiling):
    """Minimum mixture share of a superior route when all other routes score at most ceiling."""
    if not 0 <= accuracy <= 1 or not 0 <= ceiling < 1:
        raise ValueError("Expected a probability and a background ceiling below one")
    return max(0, (accuracy - ceiling) / (1 - ceiling))


def compute(results):
    decision = json.loads((results / "phase74_word_decisions.json").read_text())
    memory = json.loads((results / "phase75_item_memory.json").read_text())
    bounds = {}
    for group, data in decision.items():
        score = data["mean_balanced_accuracy"]
        bounds[group] = {str(b): {
            "point": minimum_fraction(score["mean"], b),
            "transformed_accuracy_interval": [minimum_fraction(v, b) for v in score["bootstrap95"]]
        } for b in (0.5, 0.6, 0.7, 0.8)}

    # The Phase 52 direct-pair representation. Both coordinates use all presented healthy items.
    table = memory["healthy"]["counts_by_live_then_memory"]
    total = sum(sum(row) for row in table.values())
    pair_counts = [sum(table["correct"]), sum(sum(row[:2]) for row in table.values())]
    direct = [v / total for v in pair_counts]

    # For any q in [0,1], split each observed cell in proportions q and 1-q.
    # Summing over the unobserved experience label exactly recovers every observable cell.
    observed = [v / total for row in table.values() for v in row]
    examples = {}
    for q in (0, 0.25, 0.5, 0.75, 1):
        split = [(q * p, (1 - q) * p) for p in observed]
        examples[str(q)] = max(abs(sum(parts) - p) for parts, p in zip(split, observed))
    return {"conditional_performance_bounds": bounds, "healthy_all_items": total,
            "dual_coordinates_live_correct_then_later_endorsed": {
                "numerators": pair_counts, "direct": direct, "encoded": [direct[0], 2 ** direct[1]]},
            "unrestricted_experience_fraction_identified_set": [0, 1],
            "illustrative_q_to_maximum_observable_probability_error": examples}


if __name__ == "__main__":
    print(json.dumps(compute(Path(__file__).resolve().parents[1] / "results"), indent=2, allow_nan=False))
