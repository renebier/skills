# Third-party notices

Several skills here are adapted from other MIT-licensed projects. The changes are: rewritten for Claude Code, shortened, reworded to follow the unslop rules, and in some cases merged.

| Skill | Source |
| --- | --- |
| `unslop` | pstack, `skills/unslop`. German rules added. |
| `swarm`, `ketchup`, `reframe` | pstack, skills of the same name. Cursor names replaced with Claude Code tools. |
| `explain` | pstack, `teach`, `how` and `why`, merged. |
| `wait-what` | Matt Pocock skills, `wait-what`, merged with pstack `bro`. |
| `grilling`, `handoff`, `writing-fragments`, `writing-shape` | Matt Pocock skills, skills of the same name. |
| `to-spec`, `to-tickets` | Matt Pocock skills, skills of the same name. The setup skill is replaced by a rule: GitHub issues when the repo has a GitHub remote, local files otherwise. |
| `implement` | Matt Pocock skills, `implement` and `implement-spec`, merged. Parallel tickets run through `swarm`. The `tdd` call is replaced by a short test-first loop. |
| `study` | Matt Pocock skills, `teach`, with its format files. |
| `code-review` | Matt Pocock skills, `code-review`, merged with the proof rule of pstack `interrogate`. |
| `science-review` | New. Uses the idea of pstack `principle-explain-the-number`. |

## pstack

Source: https://github.com/cursor/plugins/tree/main/pstack

```
MIT License

Copyright (c) 2026 Lauren Tan

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## Matt Pocock skills

Source: https://github.com/mattpocock/skills

```
MIT License

Copyright (c) 2026 Matt Pocock

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
