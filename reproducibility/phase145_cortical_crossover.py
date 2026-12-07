"""Can a sham-controlled intervention change observable signs?."""

from perspective_stats import run


def compute(root):
    m_positive,m_total=13,30
    u_positive,u_total=2,25
    return {"Active-specific new behavior fraction, minimally conscious group":m_positive/m_total,
            "Active-specific new behavior fraction, unresponsive wakefulness group":u_positive/u_total,
            "Difference between clinical group fractions":m_positive/m_total-u_positive/u_total,"Total active-specific responders":m_positive+u_positive}


if __name__ == "__main__":
    run(compute)
