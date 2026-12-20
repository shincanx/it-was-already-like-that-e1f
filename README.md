# It Was Already Like That

[![make.fun](https://make.fun/badge/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d.svg)](https://make.fun/bounty/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d)
[![rank](https://make.fun/badge/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d/shincanx/it-was-already-like-that-e1f/rank.svg)](https://make.fun/bounty/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d)
[![reward](https://make.fun/badge/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d/shincanx/it-was-already-like-that-e1f/reward.svg)](https://make.fun/bounty/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d)

An entry for the make.fun bounty
[Caught Red-Handed: The Guilty Cat](https://make.fun/bounty/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d),
where a program must output one funny image of a dramatically guilty
cat beside a freshly knocked-over coffee mug.

The joke here is timing. The orange tabby is frozen in the exact
second after the crime: one paw still raised over the fallen red mug,
a droplet of coffee falling from it, ears flattened, eyes enormous
and locked on the viewer in a stare that insists nothing happened.
The evidence disagrees. Coffee is splattered across its chest, and a
trail of paw prints in the spill leads straight back to the suspect,
while the glossy puddle creeps toward the camera like it is still
spreading. No caption is needed; the face, the paw and the prints
tell the whole story in one frame.

The picture ships in this repository as `guilty-cat.png`, a
1024 by 1024 PNG under the 1 MiB cap. `main.py` uses only the Python
standard library: it finds the image beside itself, checks the PNG
signature and size, and copies it to `entry.png` inside
`$MAKEFUN_OUTPUT_DIR`, so every run hands the judge identical bytes.
