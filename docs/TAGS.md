# Tags

Every `theories/<row>/theory.yaml` carries `tags:`, a list. Tags organise rows; they never combine them.

| tag | meaning |
|---|---|
| `blessed` | accepted by today's scientific community as the working theory within its stated domain, whatever its score here |
| `superseded` | was the consensus once and has been replaced (Newtonian gravity, the ether, Bohr's atom) |
| `research` | an active mainstream research programme, not established (string theory, loop quantum gravity, supersymmetry, MOND) |
| `fringe` | outside the mainstream literature |
| `built-here` | the theory or its implementation was written in this repository |
| `engineering` | an installed engineering or simulation library, scored as an implementation |
| `fixture` | a harness control (noise, oracle, cheats); not a theory |
| `domain:<pack>` | a pack the row claims as its scope (`domain:gravity`, `domain:atomic`, ...) |
| `era:<era>` | when the theory was proposed: `era:pre-1800`, `era:1800-1899`, `era:1900-1929`, `era:1930-1974`, `era:1975-today` |
| `extends:<row>` | written by the harness from `extends:`; the row is a version or a direct extension of that row |

Exactly one standing tag (`blessed`, `superseded`, `research`, `fringe`, `engineering`, `fixture`) per row.
