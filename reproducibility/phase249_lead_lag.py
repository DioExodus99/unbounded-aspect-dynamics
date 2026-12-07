"""Is sound lead interchangeable with an equal sound lag."""

from perspective_stats import run


def compute(root):
    out={}
    for name,lead,lag in [("voiced",34,173),("voiceless",25,136)]:
        out[name+" excess tolerated sound lag over lead (ms)"]=lag-lead
        out[name+" fraction of plateau on sound-lag side"]=lag/(lead+lag)
    return out


if __name__ == "__main__":
    run(compute)
