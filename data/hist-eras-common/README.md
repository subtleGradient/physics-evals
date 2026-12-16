# data/hist-eras-common

`typed.py` is the checker shared by the `data/hist-*` directories (numbers typed from the original
literature of the earlier ages of physics by the helper pk-eras, third session). Each of those directories
holds YAML files with every number as a value and as the string printed in the source, and a
`check_typed_numbers.py` that looks each string up in the text of the source under the uploads root.
The checker proves that the strings are in the source and that each value is what its string reads as.
It does not prove that the right number was taken for the right quantity; a second reader does that.
