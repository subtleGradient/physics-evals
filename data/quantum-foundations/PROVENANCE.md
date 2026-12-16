# data/quantum-foundations: numbers typed from the quantum-foundations papers

Everything here was typed from PDFs in the owner's uploads, read as text (`pdftotext -layout`); nothing was
typed from memory. Each number carries the page of the PDF and the string as the text has it.
`check_typed_numbers.py` finds every string on its page and checks that the digits of the value are inside it:

    python3 data/quantum-foundations/check_typed_numbers.py

These are born-digital arXiv PDFs, not scans: the text layer is the authors' own, and no OCR is involved. Where
a two-column layout interleaves lines, the printed string is kept short enough to lie on one line of one column.
Journal references in the `cite` fields are from memory and say so; the PDFs are the arXiv versions.

| file | source | typed by | used by |
|---|---|---|---|
| delayed_choice.yaml | 18_arxiv-quantum-foundations-papers/quantum-eraser-delayed-choice: Jacques 2007 (quant-ph/0610241), Kim 2000 (quant-ph/9903047; sentences only, it prints no numbers) | pk-bell, 2026-12-15 | quantum/delayed-choice |
| bell_tests.yaml | 18_arxiv-quantum-foundations-papers/bell-tests: Weihs 1998 (quant-ph/9810080), Hensen 2015 (1508.05949), Hensen 2016 (1603.05705), Rosenfeld 2017 (1611.04604), Shalm 2015 (1511.03189), Zhao 2003 (quant-ph/0302137), Groeblacher 2007 (0704.2529v2), the BIG Bell Test 2018 (1805.04431) | pk-bell, 2026-12-15 | quantum/bell-chsh, bell-human-choices, bell-nist-raw (inputs only), bell-munich-raw (one number), ghz-mermin, leggett-inequality |

What was read and not typed: Giustina et al. 2015 (1511.03190) report a J-value of 7.27e-6 and a pure-state
expectation of "about 4e-5"; the gap is explained in words only, so no case was made of it.

## The Innsbruck time tags (a check, not typed data)

`innsbruck_time_tags.py` reads the time tags of eight 10 s runs of 22 April 1998 from the Zenodo record 7185335
in the uploads and recomputes the coincidence matrix and S of each with the experimenters' own shift and window.
It reproduces their evaluation files (totals to 5 events in 15 000, S to 0.001), and the run that matches the
paper's "typical" one gives 2.727 ± 0.024 against the printed 2.73 ± 0.02. The eval uses the printed value.
