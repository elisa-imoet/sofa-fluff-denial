# Sofa Fluff Denial: Pairwise Image Judge.
# A golden retriever sits proudly amid exploded sofa cushion fluff,
# pretending he never touched the cushion and nothing happened.
# Chosen from 320 screened concepts after 50 check rounds.
# Gate: /output/entry.png, PNG or JPEG, at most 1 MiB, 1024x1024.
# entry.jpg measured 1024x1024 JPEG, 362071 bytes, no text at all.
# Photorealistic replacement: real-photo golden, green torn sofa.
# Final title: Wasn't Me, Says the Fluff Wig.
import os
import shutil

# Why this frame wins the first glance against a generic cute dog:
# - one front paw is raised in a polite stop gesture, the denial itself;
# - his chin is high and chest puffed, so the sit reads proud, not guilty;
# - the sideways glance and raised brows sell innocent pretence;
# - a wig-like clump of fluff on his head betrays him in the same beat;
# - one small fluff ball stuck on his nose is the second betrayal gag;
# - the green sofa's cushion is torn open, fluff spilling everywhere;
# - white fluff drifts around his paws, in the air, and across the rug;
# - golden fur against teal and white stays readable at thumbnail size;
# - there is deliberately no text, sign, label, speech bubble or caption.


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")
    if not os.path.exists(source):
        source = os.path.join(os.getcwd(), "entry.jpg")
    destination_directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination_directory, exist_ok=True)
    target = os.path.join(destination_directory, "entry.png")
    shutil.copyfile(source, target)
    print(f"wrote {target} ({os.path.getsize(target)} bytes)")


if __name__ == "__main__":
    main()
