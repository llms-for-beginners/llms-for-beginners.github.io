from say import build
# One entry per scene: (id, [line, line]). A line is what is spoken and shown as the caption. 130 to 170 words in all, 20 to 25 a scene.
# The dictionary at the end fixes pronunciation: {'as written': 'as spoken'}.
# KEEP={'token'}   # only if a word from the field can't be avoided. Explain it in the same line.
S=build([
("s00",["Your opening question?"]),
("s01",["The problem, in everyday words."]),
],{})
