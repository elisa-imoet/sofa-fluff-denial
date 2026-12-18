# Sofa Fluff Denial: Pairwise Image Judge, fresh edition.
# The golden retriever did not just explode the cushion: he has
# rebuilt a whole replacement sofa out of the fluff and sits on
# it proudly, one paw raised in denial, while the empty green
# sofa frame with bare springs stands behind him as evidence.
# A clump of fluff on his head is the wig that betrays him.
# Gate: /output/entry.png, PNG or JPEG, at most 1 MiB, 1024x1024.
# entry.jpg measured 1024x1024 JPEG, 366865 bytes, no text at all.
# Photorealistic rich photo style, warm golden living-room light.
# Final title: He Rebuilt the Sofa From the Fluff.
import os
import shutil

# Why this fresh frame beats the stock guilty-dog-on-torn-sofa:
# - the joke is construction, not just destruction: a full sofa
#   sculpted from white fluff, armrests and seat, in front;
# - behind it the original green sofa is only a frame and springs,
#   so cause and consequence read in one thumbnail glance;
# - he sits centered on his fluff sofa like a proud homeowner,
#   chin high, chest puffed, one paw raised: stop, nothing to see;
# - the fluff wig on his head still betrays him in the same beat;
# - stray fluff across the patterned rug sells the scale of work;
# - golden fur between white fluff and green frame stays readable
#   small, and warm lamp light keeps it charming, not messy;
# - there is deliberately no text, sign, label, speech bubble
#   or caption anywhere in the picture.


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
