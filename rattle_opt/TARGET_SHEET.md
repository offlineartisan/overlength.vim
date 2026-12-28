# Target Sheet — `tjdevries/overlength.vim`

## 1. Repository & Upstream Policy
- **Upstream:** `https://github.com/tjdevries/overlength.vim` (default branch: `master`)
- **Fork:** `https://github.com/offlineartisan/overlength.vim`
- **License:** MIT (`LICENSE` root file, Copyright (c) 2017 TJ DeVries; zero copyleft headers)
- **AI policy / CONTRIBUTING:** None declared
- **Open PRs:** None (`[]`)

## 2. Intended Execution Environments & Build Matrix
| Target | Hot-Path Backend | Runtime / Arch | Verification Method |
|---|---|---|---|
| Neovim / Vim (`autoload/overlength.vim`) | Vimscript interpreter (`BufEnter` autocmd + startup config) | Neovim v0.12.6 on x86-64 Linux (AMD Ryzen 9 7900X3D) | Native (`run`, Vader suite) |
| Rattle x86-64 reference | Compiled `liboverlength_rattle.so` (`-O3`, whole-program) | x86-64 Linux via `ctypes` | Native (`run`) |

## 3. Configuration Options
- `g:overlength#default_to_textwidth` (`0`, `1` default, `2`)
- `g:overlength#default_overlength` (`80`), `g:overlength#default_grace_length` (`1`), `g:overlength#highlight_to_end_of_line` (`v:true`)

## 4. Shipped-Build Impact Truth Table
- `autoload/overlength.vim`: `overlength#highlight` (invoked on every `BufEnter`) and `overlength#disable_filetypes` (invoked during startup/config).

## 5. Exactness Contract
- **Regime A (Exact discrete state/pattern semantics):** Every resulting highlight pattern and active state is identical across all settings combinations.

## 6. Role of Rattle
- `overlength_base` and `overlength_opt` (`#![total]`, `proved = True`, 0 axioms, 0 `unproved`) prove that skipping `matchdelete`+`matchadd` when `(active, col, to_eol)` is unchanged yields the exact same post-state on every input.
