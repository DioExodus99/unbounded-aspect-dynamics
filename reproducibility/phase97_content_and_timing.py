"""Compare EEG timing as a marker of a coming report and of the reported color."""
from phase86_constant_image import command
from phase96_prereport_timing import features, evaluate


def compute(root):
    data, audit = features(root)
    stable = data[data.near.eq(0)].copy()
    stable["red"] = stable.color.eq("red").astype(int)
    content = evaluate(stable,"red",balance_color=True)
    proximity = evaluate(data,"near")
    return {"screen":audit,"held_out_content":content,"held_out_report_proximity":proximity,
            "dual_reading_order_gain_proximity_then_content":{
                task:[s["order_gain"]["mean"],content[task]["order_gain"]["mean"]] for task,s in proximity.items()}}


if __name__ == "__main__":
    command(compute)
