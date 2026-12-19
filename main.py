# Wi-Fi router confession, plea-bargain mechanism.
# Rubric first: router confesses why it dies at the worst
# moment, specific absurd grudge, deadpan punch at end.
# Victim Zoom call, actor baby monitor, consequence testimony.
import os

TEXT = ("I plead guilty: I kill your Zoom at 11:47 so the "
        "baby monitor next door can testify you snore.")


def main():
    outdir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w") as fh:
        fh.write(TEXT + "\n")


main()
