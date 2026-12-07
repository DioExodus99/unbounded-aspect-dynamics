"""Produce observer records, awakening forecasts and cohort summaries."""
import argparse
from pathlib import Path

from human import ownership, sleep

if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sources",type=Path)
    parser.add_argument("out",type=Path)
    args=parser.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    frames=(*ownership(args.sources),*sleep(args.sources))
    for name,frame in zip(("ownership","ownership_summary","awakenings","sleep_scores","sleep_intervals","sleep_counts","sleep_forecasts"),frames):
        frame.to_csv(args.out/(name+".tsv"),sep="\t",index=False,na_rep="NA",float_format="%.12g")
