#!/usr/bin/env python3
"""Direct Python ctypes parity & benchmark harness for overlength.vim."""

import ctypes
import os
import statistics
import time

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SO_PATH = os.path.join(REPO_ROOT, "rattle_opt", "build", "liboverlength_rattle.so")


def load_lib():
    lib = ctypes.CDLL(SO_PATH)
    u32_p = ctypes.POINTER(ctypes.c_uint32)
    for name in ("overlength_rattle_highlight_step_base", "overlength_rattle_highlight_step_opt"):
        fn = getattr(lib, name)
        fn.argtypes = [ctypes.c_uint32] * 8 + [u32_p, ctypes.c_size_t]
        fn.restype = ctypes.c_uint32
    return lib


def check_parity(lib):
    sb = (ctypes.c_uint32 * 3)(0, 0, 0)
    so = (ctypes.c_uint32 * 3)(0, 0, 0)
    total_ops_b = 0
    total_ops_o = 0
    for enabled in (1, 0):
        for has_ft, ft_len in ((0, 0), (1, 0), (1, 100)):
            for mode in (0, 1, 2):
                for tw in (0, 78):
                    for to_eol in (0, 1):
                        for _ in range(2):
                            total_ops_b += lib.overlength_rattle_highlight_step_base(
                                enabled, has_ft, ft_len, mode, tw, 80, 1, to_eol, sb, 3
                            )
                            total_ops_o += lib.overlength_rattle_highlight_step_opt(
                                enabled, has_ft, ft_len, mode, tw, 80, 1, to_eol, so, 3
                            )
                            assert sb[0] == so[0]
                            if sb[0] == 1:
                                assert sb[1] == so[1] and sb[2] == so[2]
    assert total_ops_o < total_ops_b
    print(f"FFI_PARITY: PASS (exhaustive grid state identical; match ops base={total_ops_b} vs opt={total_ops_o})")


if __name__ == "__main__":
    lib = load_lib()
    check_parity(lib)
