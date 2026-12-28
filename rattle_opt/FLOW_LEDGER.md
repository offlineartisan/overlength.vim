# Flow Ledger — `tjdevries/overlength.vim`

## License & Policy Gate
- Root license: MIT; target file (`autoload/overlength.vim`): MIT, zero copyleft headers.
- AI policy: none declared; open PRs touching target files: none.

## Proved Rattle Crates (x86-64 Linux)
- `//base:overlength_base` (`overlength_base_test`): `#![total]`, `proved = True`, **0 axioms**, **0 `unproved`**, PASSED.
- `//opt:overlength_opt` (`overlength_opt_test`): `#![total]`, `proved = True`, **0 axioms**, **0 `unproved`**, PASSED.
- `//:overlength_bridge` + `//:liboverlength_rattle.so`: built (`-O3`, whole-program), 2 exported C ABI symbols.
- Planted-bug check on Rattle `overlength_opt`: dropping `state[2] == norm_eol` rejected by proof checker; restored to GREEN.

## Direct Python `ctypes` FFI Parity
- `FFI_PARITY`: PASS (exhaustive grid state identical; match ops `base=88` vs `opt=44`).

## Optimization Branch (`opt/skip-unchanged-match-and-batch-disable`)
- Native tests: 4/4 Vader cases (12/12 assertions) PASSED.
- Pinned CPU-0 (`flock /tmp/rattlecage-bench-cpu0.lock taskset -c 0`, AMD Ryzen 9 7900X3D, Neovim v0.12.6, 25 interleaved rounds after warm-up):

| Workload | Upstream | Native Backport | Speedup |
|---|---:|---:|---:|
| `overlength#disable_filetypes` (20 filetypes) | 492.32 us | 28.86 us | 17.06x |
| `overlength#highlight` (`BufEnter`, unchanged pattern) | 22.83 us | 12.90 us | 1.77x |
