#pragma once
#include <algorithm>
#include <array>
#include <bit>
#include <cfenv>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iomanip>
#include <iostream>
#include <limits>
#include <sstream>
#include <string>

#ifdef __FAST_MATH__
#error Fast math is incompatible with outward bounds
#endif

using namespace std;
[[noreturn]] void fail(const char *reason) {
    cerr << reason << '\n';
    exit(2);
}
using u64 = uint64_t;
double above(double x) {
    if (x == 0)
        return numeric_limits<double>::denorm_min();
    auto bits = bit_cast<u64>(x);
    return bit_cast<double>(x < 0 ? bits - 1 : bits + 1);
}
double below(double x) {
    return -above(-x);
}
double floor0(double x) {
    return max(0., below(x));
}
struct Range {
    double lo = 0, hi = 0;
};

// Table for exp(1-q-r), r nonnegative. The residual uses the alternating
// expansion through order three, with an explicit fourth order error.
constexpr int unit = 1024, tail = 32;
Range grid[tail * unit + 1];
Range negexp_small(double xlo, double xhi) {
    double lo = below(1 - above(xhi * above(.5 - below(xlo * below(1. / 6)))));
    double hi = above(1 - below(xlo * below(.5 - above(xhi * above(1. / 6)))));
    // These enclose 1-v/2+v^2/6. Multiply by -v and add 1.
    return {below(1 - above(xhi * hi)), above(above(1 - below(xlo * lo)) + 0x1p-44)};
}
void prepare() {
    if (!numeric_limits<double>::is_iec559 || fegetround() != FE_TONEAREST)
        fail("wrong arithmetic mode");
    volatile double normal = numeric_limits<double>::min();
    if (!(normal * .5 > 0 && above(-1) > -1 && below(2) < 2 && below(0) < 0))
        fail("directed rounding unavailable");
    Range e{1, 2}; // degree 19, remaining tail at most 2 times term 20
    for (int j = 20; j > 0; --j) {
        e.lo = below(1 + below(below(e.lo * below(.97802)) / j));
        e.hi = above(1 + above(above(e.hi * above(.97802)) / j));
    }
    grid[0] = e;
    Range step = negexp_small(1. / unit, 1. / unit);
    for (int i = 1; i <= tail * unit; ++i)
        grid[i] = {below(grid[i - 1].lo * step.lo), above(grid[i - 1].hi * step.hi)};
}
Range value(double r) {
    if (!(r >= 0))
        fail("negative ratio");
    if (r >= tail)
        return {0, grid[tail * unit].hi};
    int k = int(r * unit);
    double v = r - k * (1. / unit); // exact by Sterbenz, or subtraction of zero
    Range g = grid[k], e = negexp_small(v, v);
    return {below(g.lo * e.lo), above(g.hi * e.hi)};
}
using Point = array<Range, 5>;
using Simplex = array<Point, 5>;
Point middle(const Point &a, const Point &b) {
    Point p{};
    for (int i = 0; i < 5; ++i)
        if (a[i].hi + b[i].hi > 0) {
            p[i] = {floor0((a[i].lo + b[i].lo) / 2), above((a[i].hi + b[i].hi) / 2)};
        }
    return p;
}
