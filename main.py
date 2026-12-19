# Wi-Fi router confession, receipt-chain mechanism.
# Rubric first: router confesses why it dies at the worst
# moment every night, specific absurd grudge, deadpan punch
# at the end, short enough to read in two seconds.
# External actors ISP and dentist, receipt #8841 as consequence.
import os

TEXT = ("Error 404: your ISP sold my 11:47 slot to the dentist's "
        "X-ray machine, receipt #8841, and I am the alibi.")


def main():
    outdir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w") as fh:
        fh.write(TEXT + "\n")


main()
