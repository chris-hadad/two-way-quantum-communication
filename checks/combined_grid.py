"""Numerical proposal, one CPU. The independent integer inequalities decide validity."""

import collections
import itertools as it
import math

import numpy as np

from combined_sign import CUTS, SIGNS, prior, trits

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def sort_axis(t):
    return tuple(sorted(0 if i == 1 and 0 not in t else i for i in t))


def orbit(c):
    return (
        6
        // math.prod(math.factorial(k) for k in collections.Counter(c).values())
        * 2 ** sum(0 in i and 1 not in i for i in c)
    )


class Grid:
    def __init__(self, name, mode, contrast=sum):
        p = prior(name)
        cuts = sorted(set(map(sort_axis, CUTS)))
        self.r = list(it.combinations_with_replacement(cuts, 3))
        rmult = np.array(list(map(orbit, self.r)))
        assert rmult.sum() == 3375
        self.cols = list(
            it.combinations_with_replacement(sorted(set(map(sort_axis, p))), 3)
        )
        cmult = np.array(list(map(orbit, self.cols)))
        prob = (
            np.array([math.prod(p[t] for t in a) for a in self.cols])
            / sum(p.values()) ** 3
        )
        self.p = prob * cmult
        assert abs(self.p.sum() - 1) < 1.0e-12
        rank = {a: i for i, a in enumerate(self.cols)}
        support = {c: [a for a in p if sum(j in c for j in a) == 1] for c in cuts}
        col, cut, word = [], [], []
        for i, r in enumerate(self.r):
            for a in it.product(*(support[c] for c in r)):
                col.append(rank[tuple(sorted(map(sort_axis, a)))])
                cut.append(i)
                word.append(a)
        self.col = np.array(col)
        self.cut = np.array(cut)
        self.mult = rmult[self.cut]
        self.word = word
        assert np.all(np.bincount(self.col, self.mult) == 512 * cmult)
        flip = np.array(list(it.product(range(2), repeat=3)))

        def code(i):
            return np.array(word)[:, np.arange(3), i] @ [25, 5, 1]

        x, e = code(flip), code(1 - flip)
        assert x.shape == e.shape == (len(col), 8)
        values = np.array([contrast(trits(x)) for x in it.product(range(5), repeat=3)])
        signs = {"minus": (-1,), "plus": (1,), "early": SIGNS, "omit": (0,)}[mode]
        beta = np.hstack([2 + s * values[x] for s in signs])
        rows = np.hstack(
            [e + 125 * (2 * self.cut[:, None] + j) for j in range(len(signs))]
        )
        self.total = 16 if mode == "omit" else 32
        self.zero = beta.sum(axis=1) == 0
        self.cell, pos = np.where(beta > 0)
        self.y = rows[self.cell, pos]
        self.b = beta[self.cell, pos] / self.total
        self.logb = np.log(self.b)
        self.e = np.maximum(beta.sum(axis=1), 1) / self.total
        self.mode = mode
        self.name = name

    def norm(self, w):
        tot = np.bincount(self.col, self.mult * w)
        return w * (self.p / tot)[self.col]

    def gradient(self, w):
        z = np.bincount(self.y, self.b * w[self.cell])
        grad = np.bincount(
            self.cell, self.b * (np.log(z[self.y]) - self.logb), minlength=len(w)
        ) - self.e * np.log(w)
        grad[self.zero] = 0
        return grad

    def steps(self, w, n, eta=1.5):
        for _ in range(n):
            g = self.gradient(w)
            a = np.bincount(self.col, g * w * self.mult) / self.p
            w = self.norm(
                np.maximum(w * np.exp(eta * (g - a[self.col]) / self.e), 1.0e-120)
            )
        return w

    def nesterov(self, w, n, restart=160):
        prev = np.log(w)
        for i in range(n):
            logw = np.log(w)
            k = i % restart
            w = self.norm(
                np.exp(np.clip(logw + (logw - prev) * (k / (k + 3)), -240, 0))
            )
            g = self.gradient(w)
            a = np.bincount(self.col, g * w * self.mult) / self.p
            w = self.norm(np.maximum(w * np.exp((g - a[self.col]) / self.e), 1.0e-100))
            prev = logw
        return w
