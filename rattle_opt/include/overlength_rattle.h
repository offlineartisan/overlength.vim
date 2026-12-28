#ifndef OVERLENGTH_RATTLE_H
#define OVERLENGTH_RATTLE_H

#include <stddef.h>
#include <stdint.h>

#ifdef __cplusplus
extern "C" {
#endif

/*
 * Preconditions:
 * - state_ptr non-NULL with state_len >= 3.
 * - ft_len, tw, default_len < 100000; 1 <= grace < 1000.
 * Updates state[0..3] = [active, col, norm_eol] and returns match mutation count.
 */
uint32_t overlength_rattle_highlight_step_base(
    uint32_t enabled, uint32_t has_ft, uint32_t ft_len,
    uint32_t mode, uint32_t tw, uint32_t default_len,
    uint32_t grace, uint32_t to_eol,
    uint32_t *state_ptr, size_t state_len);

uint32_t overlength_rattle_highlight_step_opt(
    uint32_t enabled, uint32_t has_ft, uint32_t ft_len,
    uint32_t mode, uint32_t tw, uint32_t default_len,
    uint32_t grace, uint32_t to_eol,
    uint32_t *state_ptr, size_t state_len);

#ifdef __cplusplus
}
#endif

#endif /* OVERLENGTH_RATTLE_H */
