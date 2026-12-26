#include <cstdio>
#include <cstdlib>
#include <gmp.h>
#include <mpfr.h>
static inline double drand48() { return std::rand() / (RAND_MAX + 1.0); }  // used only by the solver's noise control
// the gmpy2 MPFR DLL has its own C runtime, so it must not be handed this program's FILE*
static inline int win_mpfr_fprintf(std::FILE* f, const char* fmt, int prec, const mpfr_t x) {
    char b[512];
    int n = mpfr_snprintf(b, sizeof b, fmt, prec, x);
    std::fputs(b, f);
    return n;
}
#define mpfr_fprintf win_mpfr_fprintf
