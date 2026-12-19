# Wi-Fi router confession, landlord-camera grudge mechanism.
# Rubric first: router confesses why it dies at the worst
# moment every night, specific absurd grudge, deadpan punch
# at the end, short enough to read in two seconds.
# External actor landlord, consequence blame lands on router.
import os

TEXT = ("I die at 11:47 every night because your landlord's "
        "security cameras get the bandwidth and I get the blame.")


def main():
    outdir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w") as fh:
        fh.write(TEXT + "\n")


main()
