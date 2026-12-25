<div align="center">

# ⚡ Bit Playground

**Converts numbers between bases 2 to 16 by hand, and shows bitwise operators and float precision at work.**

<a href="https://github.com/fifthdivisionghost/bit-playground/actions/workflows/tests.yml"><img alt="Test status" src="https://github.com/fifthdivisionghost/bit-playground/actions/workflows/tests.yml/badge.svg"></a>
<img alt="python: 3.8+" src="https://img.shields.io/badge/python-3.8%2B-c084fc?style=flat-square">
<img alt="dependencies: none" src="https://img.shields.io/badge/dependencies-none-c084fc?style=flat-square">

<img src="assets/demo.svg" alt="Bit Playground running in a terminal">

</div>

## ✨ Features

- Base conversion written with % and //, without `bin()` or `hex()`
- AND, OR and XOR lined up bit by bit
- Shows why `0.1 + 0.2` is not equal to `0.3`

## 🚀 Quick start

```bash
git clone https://github.com/fifthdivisionghost/bit-playground.git
cd bit-playground
python3 main.py
```

Needs Python 3.8 or newer. There is nothing to install.

## 🧩 Python concepts used

`Binary and hex` · `Bitwise operators` · `% and //` · `Float precision` · `ValueError`

## 📁 Project layout

| File | What it holds |
| --- | --- |
| [`bits.py`](bits.py) | The logic, with no input or printing |
| [`main.py`](main.py) | Menus, prompts and printing |
| [`test_bits.py`](test_bits.py) | Unit tests |

## 🧪 Tests

```bash
python3 -m unittest
```

The same tests run on GitHub for Python 3.8 and 3.13 after every push.
