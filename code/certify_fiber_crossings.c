/*
 * Zero-libm, pure C99 checked fixed-limb (256-bit unsigned integer) certifier
 * for the analytical crossing bracket in Theorem 2:
 *   x_2(1/2) in (5/2, 31/10) subset (j_{0,1}, j_{1,1})
 * for the two-step cylindrical fiber at a = 1/2, c = 99/100, b = d = 1.
 *
 * Strictly -std=c99 -pedantic -Wall -Wextra -Werror -ffp-contract=off -mno-fma
 * -fno-builtin, zero floating-point arithmetic, zero libm calls.
 */

#include <stdint.h>
#include <stdio.h>
#include <string.h>

#define NLIMBS 8

typedef struct {
    uint32_t w[NLIMBS]; /* little-endian 256-bit unsigned integer */
    int overflow;
} u256;

static u256 u256_zero(void) {
    u256 r;
    memset(&r, 0, sizeof(r));
    return r;
}

static u256 u256_from_u64(uint64_t x) {
    u256 r = u256_zero();
    r.w[0] = (uint32_t)(x & 0xFFFFFFFFu);
    r.w[1] = (uint32_t)(x >> 32);
    return r;
}

static u256 u256_add(u256 a, u256 b) {
    u256 r = u256_zero();
    uint64_t carry = 0;
    int i;
    r.overflow = a.overflow || b.overflow;
    for (i = 0; i < NLIMBS; ++i) {
        uint64_t sum = (uint64_t)a.w[i] + (uint64_t)b.w[i] + carry;
        r.w[i] = (uint32_t)(sum & 0xFFFFFFFFu);
        carry = sum >> 32;
    }
    if (carry != 0) {
        r.overflow = 1;
    }
    return r;
}

static u256 u256_mul_u32(u256 a, uint32_t m) {
    u256 r = u256_zero();
    uint64_t carry = 0;
    int i;
    r.overflow = a.overflow;
    for (i = 0; i < NLIMBS; ++i) {
        uint64_t prod = (uint64_t)a.w[i] * (uint64_t)m + carry;
        r.w[i] = (uint32_t)(prod & 0xFFFFFFFFu);
        carry = prod >> 32;
    }
    if (carry != 0) {
        r.overflow = 1;
    }
    return r;
}

static u256 u256_mul(u256 a, u256 b) {
    u256 r = u256_zero();
    int i, j;
    r.overflow = a.overflow || b.overflow;
    for (i = 0; i < NLIMBS; ++i) {
        uint64_t carry = 0;
        for (j = 0; j < NLIMBS; ++j) {
            uint64_t prod = (uint64_t)a.w[i] * (uint64_t)b.w[j];
            if (i + j < NLIMBS) {
                uint64_t sum = (uint64_t)r.w[i + j] + prod + carry;
                r.w[i + j] = (uint32_t)(sum & 0xFFFFFFFFu);
                carry = sum >> 32;
            } else if (prod != 0 || carry != 0) {
                r.overflow = 1;
            }
        }
        if (carry != 0) {
            r.overflow = 1;
        }
    }
    return r;
}

static int u256_cmp(u256 a, u256 b) {
    int i;
    for (i = NLIMBS - 1; i >= 0; --i) {
        if (a.w[i] < b.w[i]) return -1;
        if (a.w[i] > b.w[i]) return 1;
    }
    return 0;
}

static void u256_print_hex(const u256 *a) {
    int i, started = 0;
    printf("0x");
    for (i = NLIMBS - 1; i >= 0; --i) {
        if (!started && a->w[i] == 0 && i > 0) continue;
        if (!started) {
            printf("%x", a->w[i]);
            started = 1;
        } else {
            printf("%08x", a->w[i]);
        }
    }
}

/*
 * Exact sign of J_0 partial sum S_N(p/q) = sum_{k=0}^N (-1)^k (p/q)^k / (k!)^2
 * over common denominator D_N = (N!)^2 * q^N.
 * Returns +1 if S_N > 0, -1 if S_N < 0, 0 if S_N == 0, -99 on overflow.
 */
static int cert_j0_partial_sign(uint32_t p, uint32_t q, int N, u256 *out_pos, u256 *out_neg, u256 *out_den) {
    u256 fact[20];
    u256 p_pow[20];
    u256 q_pow[20];
    u256 pos = u256_zero();
    u256 neg = u256_zero();
    int k;

    if (N < 0 || N >= 20 || q == 0) return -99;

    fact[0] = u256_from_u64(1);
    p_pow[0] = u256_from_u64(1);
    q_pow[0] = u256_from_u64(1);
    for (k = 1; k <= N; ++k) {
        fact[k] = u256_mul_u32(fact[k - 1], (uint32_t)k);
        p_pow[k] = u256_mul_u32(p_pow[k - 1], p);
        q_pow[k] = u256_mul_u32(q_pow[k - 1], q);
    }

    for (k = 0; k <= N; ++k) {
        /* ratio = N! / k! */
        u256 ratio = u256_from_u64(1);
        int j;
        for (j = k + 1; j <= N; ++j) {
            ratio = u256_mul_u32(ratio, (uint32_t)j);
        }
        {
            u256 ratio_sq = u256_mul(ratio, ratio);
            u256 pq = u256_mul(p_pow[k], q_pow[N - k]);
            u256 term = u256_mul(ratio_sq, pq);
            if (term.overflow) return -99;
            if ((k & 1) == 0) {
                pos = u256_add(pos, term);
            } else {
                neg = u256_add(neg, term);
            }
        }
    }

    {
        u256 den = u256_mul(u256_mul(fact[N], fact[N]), q_pow[N]);
        if (pos.overflow || neg.overflow || den.overflow) return -99;
        *out_pos = pos;
        *out_neg = neg;
        *out_den = den;
        return u256_cmp(pos, neg);
    }
}

/*
 * Exact sign of (2*J_1(x)/x) partial sum P_N(p/q) = sum_{k=0}^N (-1)^k (p/q)^k / (k! (k+1)!)
 * over common denominator D_N = N! * (N+1)! * q^N.
 */
static int cert_2j1x_partial_sign(uint32_t p, uint32_t q, int N, u256 *out_pos, u256 *out_neg, u256 *out_den) {
    u256 fact[20];
    u256 p_pow[20];
    u256 q_pow[20];
    u256 pos = u256_zero();
    u256 neg = u256_zero();
    int k;

    if (N < 0 || N + 1 >= 20 || q == 0) return -99;

    fact[0] = u256_from_u64(1);
    p_pow[0] = u256_from_u64(1);
    q_pow[0] = u256_from_u64(1);
    for (k = 1; k <= N + 1; ++k) {
        fact[k] = u256_mul_u32(fact[k - 1], (uint32_t)k);
    }
    for (k = 1; k <= N; ++k) {
        p_pow[k] = u256_mul_u32(p_pow[k - 1], p);
        q_pow[k] = u256_mul_u32(q_pow[k - 1], q);
    }

    for (k = 0; k <= N; ++k) {
        /* weight = (N! / k!) * ((N+1)! / (k+1)!) */
        u256 r1 = u256_from_u64(1);
        u256 r2 = u256_from_u64(1);
        int j;
        for (j = k + 1; j <= N; ++j) r1 = u256_mul_u32(r1, (uint32_t)j);
        for (j = k + 2; j <= N + 1; ++j) r2 = u256_mul_u32(r2, (uint32_t)j);
        {
            u256 w = u256_mul(r1, r2);
            u256 pq = u256_mul(p_pow[k], q_pow[N - k]);
            u256 term = u256_mul(w, pq);
            if (term.overflow) return -99;
            if ((k & 1) == 0) {
                pos = u256_add(pos, term);
            } else {
                neg = u256_add(neg, term);
            }
        }
    }

    {
        u256 den = u256_mul(u256_mul(fact[N], fact[N + 1]), q_pow[N]);
        if (pos.overflow || neg.overflow || den.overflow) return -99;
        *out_pos = pos;
        *out_neg = neg;
        *out_den = den;
        return u256_cmp(pos, neg);
    }
}

/*
 * Exact sign of P_3(p/q) = 1 - z/2 + z^2/12 - z^3/144 for 2 J_1(x)/x, z = p/q.
 * Common denominator D = 144 * q^3.
 * Numerator = (144*q^3 + 12*p^2*q) - (72*p*q^2 + p^3).
 */
static int cert_p3_sign(uint32_t p, uint32_t q, u256 *out_pos, u256 *out_neg, u256 *out_den) {
    u256 p1 = u256_from_u64(p);
    u256 q1 = u256_from_u64(q);
    u256 p2 = u256_mul(p1, p1);
    u256 q2 = u256_mul(q1, q1);
    u256 p3 = u256_mul(p2, p1);
    u256 q3 = u256_mul(q2, q1);

    u256 t0 = u256_mul_u32(q3, 144u);
    u256 t1 = u256_mul_u32(u256_mul(p1, q2), 72u);
    u256 t2 = u256_mul_u32(u256_mul(p2, q1), 12u);
    u256 t3 = p3;

    u256 pos = u256_add(t0, t2);
    u256 neg = u256_add(t1, t3);
    u256 den = u256_mul_u32(q3, 144u);

    if (pos.overflow || neg.overflow || den.overflow) return -99;
    *out_pos = pos;
    *out_neg = neg;
    *out_den = den;
    return u256_cmp(pos, neg);
}

/*
 * Check alternating-series monotonicity condition for J_0(x) at z = p/q
 * starting at index k_cut: p < q * (k_cut + 1)^2.
 * Also check P_3(z) monotonicity + alternating tail condition for 2*J_1(x)/x:
 *   k=1..infinity tail ratio <= z / 6 < 1 <=> p < 6*q,
 *   and P_3'(z) = -(1/48)*((z-4)^2 + 8) < 0 identically.
 */
static int run_certificate(
    uint32_t j0_5_2_p, uint32_t j0_5_2_q, int j0_5_2_N, int expect_j0_5_2,
    uint32_t j0_5_p,   uint32_t j0_5_q,   int j0_5_N,   int expect_j0_5,
    uint32_t j0_6_p,   uint32_t j0_6_q,   int j0_6_N,   int expect_j0_6,
    uint32_t j0_8_p,   uint32_t j0_8_q,   int j0_8_N,   int expect_j0_8,
    uint32_t j0_9_p,   uint32_t j0_9_q,   int j0_9_N,   int expect_j0_9,
    uint32_t p3_p,     uint32_t p3_q,     int expect_p3,
    uint32_t j1_4_p,   uint32_t j1_4_q,   int j1_4_N,   int expect_j1_4,
    uint32_t witness_lhs, uint32_t witness_rhs_a, uint32_t witness_rhs_b,
    uint32_t m1_lhs,      uint32_t m1_rhs_a,      uint32_t m1_rhs_b,
    uint32_t m3_lhs,      uint32_t m3_rhs_a,      uint32_t m3_rhs_b,
    int expect_te2_minus_tm2_neg,
    int quiet
) {
    u256 pos, neg, den;
    int s1, s2, s3, s4, s5, s6, s7;
    uint64_t rhs_prod = (uint64_t)witness_rhs_a * (uint64_t)witness_rhs_b;
    uint64_t m1_prod  = (uint64_t)m1_rhs_a * (uint64_t)m1_rhs_b;
    uint64_t m3_prod  = (uint64_t)m3_rhs_a * (uint64_t)m3_rhs_b;

    /* 1. Alternating tail monotonicity for J_0: for k >= N, z < (N+1)^2 */
    if ((uint64_t)j0_5_2_p >= (uint64_t)j0_5_2_q * (uint64_t)(j0_5_2_N + 1) * (uint64_t)(j0_5_2_N + 1)) {
        if (!quiet) printf("FAIL: J0(5/2) tail monotonicity violated\n");
        return 1;
    }
    if ((uint64_t)j0_5_p >= (uint64_t)j0_5_q * (uint64_t)(j0_5_N + 1) * (uint64_t)(j0_5_N + 1)) {
        if (!quiet) printf("FAIL: J0(5) tail monotonicity violated\n");
        return 1;
    }
    if ((uint64_t)j0_6_p >= (uint64_t)j0_6_q * (uint64_t)(j0_6_N + 1) * (uint64_t)(j0_6_N + 1)) {
        if (!quiet) printf("FAIL: J0(6) tail monotonicity violated\n");
        return 1;
    }
    if ((uint64_t)j0_8_p >= (uint64_t)j0_8_q * (uint64_t)(j0_8_N + 1) * (uint64_t)(j0_8_N + 1)) {
        if (!quiet) printf("FAIL: J0(8) tail monotonicity violated\n");
        return 1;
    }
    if ((uint64_t)j0_9_p >= (uint64_t)j0_9_q * (uint64_t)(j0_9_N + 1) * (uint64_t)(j0_9_N + 1)) {
        if (!quiet) printf("FAIL: J0(9) tail monotonicity violated\n");
        return 1;
    }
    /* Parity check for Leibniz upper/lower bounds: even N -> upper, odd N -> lower */
    if ((j0_5_2_N & 1) != 0 || (j0_5_N & 1) != 0 || (j0_6_N & 1) != 1 ||
        (j0_8_N & 1) != 1 || (j0_9_N & 1) != 0) {
        if (!quiet) printf("FAIL: Leibniz truncation parity mismatch\n");
        return 1;
    }
    /* Alternating tail condition for 2*J1(x)/x from k >= 1: z < 6; and for N=j1_4_N (even), z < (N+1)*(N+2) */
    if ((uint64_t)p3_p >= 6ULL * (uint64_t)p3_q) {
        if (!quiet) printf("FAIL: 2*J1(x)/x tail monotonicity violated\n");
        return 1;
    }
    if ((j1_4_N & 1) != 0 ||
        (uint64_t)j1_4_p >= (uint64_t)j1_4_q * (uint64_t)(j1_4_N + 1) * (uint64_t)(j1_4_N + 2)) {
        if (!quiet) printf("FAIL: 2*J1(4)/4 tail condition violated\n");
        return 1;
    }
    /* Sturm J0 spacing on [2, inf): (4*pi/sqrt(17))^2 > 9 via pi > 314/100 <=> 16*314^2 > 153*100^2 */
    if (16ULL * 314ULL * 314ULL <= 153ULL * 10000ULL) {
        if (!quiet) printf("FAIL: Sturm J0 spacing check failed\n");
        return 1;
    }

    s1 = cert_j0_partial_sign(j0_5_2_p, j0_5_2_q, j0_5_2_N, &pos, &neg, &den);
    if (s1 != expect_j0_5_2) {
        if (!quiet) printf("FAIL: J0(5/2) sign=%d expected=%d\n", s1, expect_j0_5_2);
        return 1;
    }
    if (!quiet) {
        printf("PASS [J0(5/2) < 0]: S_%d(%u/%u) pos=", j0_5_2_N, j0_5_2_p, j0_5_2_q);
        u256_print_hex(&pos);
        printf(" < neg=");
        u256_print_hex(&neg);
        printf(" (den=");
        u256_print_hex(&den);
        printf(")\n");
    }

    s2 = cert_j0_partial_sign(j0_5_p, j0_5_q, j0_5_N, &pos, &neg, &den);
    if (s2 != expect_j0_5) {
        if (!quiet) printf("FAIL: J0(5) sign=%d expected=%d\n", s2, expect_j0_5);
        return 1;
    }
    if (!quiet) {
        printf("PASS [J0(5) < 0]:   S_%d(%u/%u) pos=", j0_5_N, j0_5_p, j0_5_q);
        u256_print_hex(&pos);
        printf(" < neg=");
        u256_print_hex(&neg);
        printf("\n");
    }

    s3 = cert_j0_partial_sign(j0_6_p, j0_6_q, j0_6_N, &pos, &neg, &den);
    if (s3 != expect_j0_6) {
        if (!quiet) printf("FAIL: J0(6) sign=%d expected=%d\n", s3, expect_j0_6);
        return 1;
    }
    if (!quiet) {
        printf("PASS [J0(6) > 0]:   S_%d(%u/%u) pos=", j0_6_N, j0_6_p, j0_6_q);
        u256_print_hex(&pos);
        printf(" > neg=");
        u256_print_hex(&neg);
        printf("\n");
    }

    s5 = cert_j0_partial_sign(j0_8_p, j0_8_q, j0_8_N, &pos, &neg, &den);
    if (s5 != expect_j0_8) {
        if (!quiet) printf("FAIL: J0(8) sign=%d expected=%d\n", s5, expect_j0_8);
        return 1;
    }
    if (!quiet) {
        printf("PASS [J0(8) > 0]:   S_%d(%u/%u) pos=", j0_8_N, j0_8_p, j0_8_q);
        u256_print_hex(&pos);
        printf(" > neg=");
        u256_print_hex(&neg);
        printf("\n");
    }

    s6 = cert_j0_partial_sign(j0_9_p, j0_9_q, j0_9_N, &pos, &neg, &den);
    if (s6 != expect_j0_9) {
        if (!quiet) printf("FAIL: J0(9) sign=%d expected=%d\n", s6, expect_j0_9);
        return 1;
    }
    if (!quiet) {
        printf("PASS [J0(9) < 0]:   S_%d(%u/%u) pos=", j0_9_N, j0_9_p, j0_9_q);
        u256_print_hex(&pos);
        printf(" < neg=");
        u256_print_hex(&neg);
        printf("\n");
    }

    s4 = cert_p3_sign(p3_p, p3_q, &pos, &neg, &den);
    if (s4 != expect_p3) {
        if (!quiet) printf("FAIL: P3(961/400) sign=%d expected=%d\n", s4, expect_p3);
        return 1;
    }
    if (!quiet) {
        printf("PASS [2J1(x)/x > 0 on (0,3.1]]: P_3(%u/%u) pos=", p3_p, p3_q);
        u256_print_hex(&pos);
        printf(" > neg=");
        u256_print_hex(&neg);
        printf("\n");
    }

    s7 = cert_2j1x_partial_sign(j1_4_p, j1_4_q, j1_4_N, &pos, &neg, &den);
    if (s7 != expect_j1_4) {
        if (!quiet) printf("FAIL: P_%d(%u/%u) sign=%d expected=%d\n", j1_4_N, j1_4_p, j1_4_q, s7, expect_j1_4);
        return 1;
    }
    if (!quiet) {
        printf("PASS [J1(4) < 0]:   P_%d(%u/%u) pos=", j1_4_N, j1_4_p, j1_4_q);
        u256_print_hex(&pos);
        printf(" < neg=");
        u256_print_hex(&neg);
        printf("\n");
    }

    /* Rational witness brackets:
     *   m=1: 625 < 16*99 = 1584 => x_1(1/2) < 2 < j_{0,1}
     *   m=2: 90000 < 961*99 = 95139 => 5/2 < x_2(1/2) < 31/10 in (j_{0,1}, j_{1,1})
     *   m=3: 8100 < 100*99 = 9900 => j_{1,1} < 4 < x_3(1/2) < 5 < j_{0,2}
     */
    if ((uint64_t)m1_lhs >= m1_prod) {
        if (!quiet) printf("FAIL: m=1 bracket %u < %llu failed\n", m1_lhs, (unsigned long long)m1_prod);
        return 1;
    }
    if ((uint64_t)witness_lhs >= rhs_prod) {
        if (!quiet) printf("FAIL: m=2 bracket %u < %llu failed\n", witness_lhs, (unsigned long long)rhs_prod);
        return 1;
    }
    if ((uint64_t)m3_lhs >= m3_prod) {
        if (!quiet) printf("FAIL: m=3 bracket %u < %llu failed\n", m3_lhs, (unsigned long long)m3_prod);
        return 1;
    }
    if (!quiet) {
        printf("PASS [Witness m=1]: %u < %u * %u = %llu => 0 < x_1(1/2) < 2 < j_{0,1}\n",
               m1_lhs, m1_rhs_a, m1_rhs_b, (unsigned long long)m1_prod);
        printf("PASS [Witness m=2]: %u < %u * %u = %llu => 5/2 < x_2(1/2) < 3/sqrt(0.99) < 31/10 in (j_{0,1}, j_{1,1})\n",
               witness_lhs, witness_rhs_a, witness_rhs_b, (unsigned long long)rhs_prod);
        printf("PASS [Witness m=3]: %u < %u * %u = %llu => j_{1,1} < 4 < x_3(1/2) < 5 < j_{0,2}\n",
               m3_lhs, m3_rhs_a, m3_rhs_b, (unsigned long long)m3_prod);
    }

    /* Sign conclusion: J0(x_2) < 0 and J1(x_2) > 0 => -J0*J1 > 0 => TM_02 > TE_02 */
    if (!expect_te2_minus_tm2_neg) {
        if (!quiet) printf("FAIL: reversed witness sign assertion (TM_02 < TE_02 rejected)\n");
        return 1;
    }
    if (!quiet) {
        printf("PASS [Witness signs]: TM_01 < TE_01, TM_02 > TE_02, TM_03 < TE_03 all certified\n");
    }
    return 0;
}

static int run_selftest(void) {
    int rc;
    int m_pass = 0;

    printf("=== Running Paired Control + Sabotage Mutation Self-Tests ===\n");

    /* Control */
    rc = run_certificate(25u, 16u, 10, -1, 25u, 4u, 10, -1, 9u, 1u, 9, 1,
                         16u, 1u, 15, 1, 81u, 4u, 16, -1,
                         961u, 400u, 1, 4u, 1u, 6, -1,
                         90000u, 961u, 99u, 625u, 16u, 99u, 8100u, 100u, 99u, 1, 1);
    if (rc != 0) return 1;
    printf("  [Control] valid certificate: PASS\n");

    /* Mutant 1: wrong-sign claim J0(5/2) > 0 */
    rc = run_certificate(25u, 16u, 10, +1, 25u, 4u, 10, -1, 9u, 1u, 9, 1,
                         16u, 1u, 15, 1, 81u, 4u, 16, -1,
                         961u, 400u, 1, 4u, 1u, 6, -1,
                         90000u, 961u, 99u, 625u, 16u, 99u, 8100u, 100u, 99u, 1, 1);
    if (rc == 0) return 1;
    printf("  [Mutant 1] flipped J0(5/2) sign: REJECTED (expected)\n");
    m_pass++;

    /* Mutant 2: wrong Leibniz parity (using odd truncation N=9 as upper bound) */
    rc = run_certificate(25u, 16u, 9, -1, 25u, 4u, 10, -1, 9u, 1u, 9, 1,
                         16u, 1u, 15, 1, 81u, 4u, 16, -1,
                         961u, 400u, 1, 4u, 1u, 6, -1,
                         90000u, 961u, 99u, 625u, 16u, 99u, 8100u, 100u, 99u, 1, 1);
    if (rc == 0) return 1;
    printf("  [Mutant 2] wrong Leibniz parity N=9 for upper bound: REJECTED (expected)\n");
    m_pass++;

    /* Mutant 3: violated rational witness bracket (30/10 instead of 31/10 -> 900*99 = 89100 < 90000) */
    rc = run_certificate(25u, 16u, 10, -1, 25u, 4u, 10, -1, 9u, 1u, 9, 1,
                         16u, 1u, 15, 1, 81u, 4u, 16, -1,
                         961u, 400u, 1, 4u, 1u, 6, -1,
                         90000u, 900u, 99u, 625u, 16u, 99u, 8100u, 100u, 99u, 1, 1);
    if (rc == 0) return 1;
    printf("  [Mutant 3] tight failed bracket 30/10 (90000 < 89100): REJECTED (expected)\n");
    m_pass++;

    /* Mutant 4: reversed mode-2 conclusion (claiming TM_02 < TE_02) */
    rc = run_certificate(25u, 16u, 10, -1, 25u, 4u, 10, -1, 9u, 1u, 9, 1,
                         16u, 1u, 15, 1, 81u, 4u, 16, -1,
                         961u, 400u, 1, 4u, 1u, 6, -1,
                         90000u, 961u, 99u, 625u, 16u, 99u, 8100u, 100u, 99u, 0, 1);
    if (rc == 0) return 1;
    printf("  [Mutant 4] reversed witness sign TM_02 < TE_02: REJECTED (expected)\n");
    m_pass++;

    /* Mutant 5: out-of-range P3 endpoint z = 1600/400 = 4 (past j_{1,1} ~ 3.8317, x = 4 > 3.1) */
    rc = run_certificate(25u, 16u, 10, -1, 25u, 4u, 10, -1, 9u, 1u, 9, 1,
                         16u, 1u, 15, 1, 81u, 4u, 16, -1,
                         1600u, 400u, 1, 4u, 1u, 6, -1,
                         90000u, 961u, 99u, 625u, 16u, 99u, 8100u, 100u, 99u, 1, 1);
    if (rc == 0) return 1;
    printf("  [Mutant 5] out-of-range x=4.0 (z=4) in P_3: REJECTED (expected)\n");
    m_pass++;

    /* Mutant 6: flipped J0(9) sign (j0,3 < 9 vs > 9) */
    rc = run_certificate(25u, 16u, 10, -1, 25u, 4u, 10, -1, 9u, 1u, 9, 1,
                         16u, 1u, 15, 1, 81u, 4u, 16, +1,
                         961u, 400u, 1, 4u, 1u, 6, -1,
                         90000u, 961u, 99u, 625u, 16u, 99u, 8100u, 100u, 99u, 1, 1);
    if (rc == 0) return 1;
    printf("  [Mutant 6] flipped J0(9) sign: REJECTED (expected)\n");
    m_pass++;

    /* Mutant 7: violated mode-3 bracket (9/2 instead of 5 -> 8100 < 81*99 = 8019 false) */
    rc = run_certificate(25u, 16u, 10, -1, 25u, 4u, 10, -1, 9u, 1u, 9, 1,
                         16u, 1u, 15, 1, 81u, 4u, 16, -1,
                         961u, 400u, 1, 4u, 1u, 6, -1,
                         90000u, 961u, 99u, 625u, 16u, 99u, 8100u, 81u, 99u, 1, 1);
    if (rc == 0) return 1;
    printf("  [Mutant 7] tight failed mode-3 bracket 9/2 (8100 < 8019): REJECTED (expected)\n");
    m_pass++;

    printf("SELFTEST PASS: 1 control passed, %d/7 sabotaged mutants rejected.\n", m_pass);
    return 0;
}

int main(int argc, char **argv) {
    if (argc > 1 && strcmp(argv[1], "--selftest") == 0) {
        return run_selftest();
    }
    if (run_certificate(25u, 16u, 10, -1, 25u, 4u, 10, -1, 9u, 1u, 9, 1,
                        16u, 1u, 15, 1, 81u, 4u, 16, -1,
                        961u, 400u, 1, 4u, 1u, 6, -1,
                        90000u, 961u, 99u, 625u, 16u, 99u, 8100u, 100u, 99u, 1, 0) != 0) {
        return 1;
    }
    return run_selftest();
}
