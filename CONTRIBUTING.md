# Contributing

## How code is commented here
This repo is meant to be read by people learning, and by AI assistants. Comments are written so
that someone new to the codebase understands **what** a piece does, **why** it's done that way,
and **where** it sits in the pipeline, without opening other files first.

- **Every module** starts with a docstring covering where it sits in the data flow (a small diagram
  is welcome), the rules it must keep (e.g. "never alter the source text"), and any concept a
  newcomer needs (e.g. what a DataFrame is).
- **Every function** has a docstring covering the input format (paste a real sample line), what it
  returns (columns and types) and its arguments.
- **Inline comments explain *why*, not just *what*.** For example, `# remove ONLY "\n"; .strip() would
  change the source text` is better than `# strip line`.
- **Every test** says what claim about the data it checks and why that claim matters.
- **Numbers in comments come with their source**: "6,236 (Tanzil, Kufan count)", not just "6,236".
- When something surprising happened while writing the code, leave a note so the next person
  doesn't fall into the same trap.
