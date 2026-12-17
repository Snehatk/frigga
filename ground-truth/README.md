# Ground Truth (Oracle)

This folder is the verified reference used to check Code0's answers against the actual `psf/requests` source code.

## Reference Snapshot

- **Upstream Repository:** `https://github.com/psf/requests`
- **Local Clone Path:** `target-repo/requests/` (gitignored)
- **Commit SHA:** `76dfda3dbbe33933fa68700320ad889a3b97aa6a` (`76dfda3d`)
- **Nearest Tag:** `v2.34.2-31-g76dfda3d`

## Files in This Folder

- [`symbol_index.md`](symbol_index.md): Every top-level class, method, and function in `src/requests/*.py` with exact line ranges, generated via Python's `ast` module.
- [`import_graph.md`](import_graph.md): Internal and external imports for each module, plus a reverse-dependency table ("who imports this module").
- [`answer_key.md`](answer_key.md): Expected key facts, `file:line` citations, shell verification commands, and hallucination checks for each Code0 prompt (`AK-01` to `AK-20`).

## How to Rebuild If Your Fork Uses a Different Commit

Your Frigga-connected fork must match the commit indexed by Code0. If your fork's latest commit SHA differs from `76dfda3dbbe33933fa68700320ad889a3b97aa6a`, run from the project root:

```bash
python scripts/build_ground_truth.py --repo <path-to-your-fork-clone>
```

Then re-check line numbers in `ground-truth/answer_key.md` before marking any accuracy test as `Inaccurate`.
