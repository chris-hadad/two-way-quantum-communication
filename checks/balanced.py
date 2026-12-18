"""Check the complete fixed-design comparison from a clean checkout."""

from hashlib import sha256
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent / "balanced"
PINS = {
    "all.cpp": "cb31f2a7669d3f0327da323b07676ca42753110d6d80515db903713aa228d45f",
    "ball.cpp": "f38e2b27cd0def2cbf2f68303799364b919e16a7701934682a402507822ee4c9",
    "bands.py": "a8743a683956e2f4dd546892d9513c062f550393d0d199cc598ce45b3e4ae40c",
    "bounds_test.cpp": "fca52669451dd8da2e5d1fff32d06775fe740b49cf952de6e2d3cc0ac93acceb",
    "controls.py": "0d4a53d6eb7ccd3368d5a7b39a77f6cb61b927464415c4c8f0b1aa0942acf7be",
    "costs.cpp": "89fc5e7902d0435f88df3639f9caf73f0cb7f1615e4f05a968c46a01566d08af",
    "costs.hpp": "898547aa8edd0851554cfd787a0248199b5a95b88c81d50172c2619c394bc28b",
    "covers.py": "37488eeeaa053431e33ba9f68a7a25e1e0b9868eb71c40dee7ab00056dfacb79",
    "double.py": "60f5dec3fb35d7dad3ee1a80abbff12ebefa4d9b5c9f92abf1a530e42a24125a",
    "early_tests.py": "45ecc3771ba67f64219d4c27e7176b6ebbbf75b5e2443f8a4bc1ce108084d435",
    "fixtures.py": "86f5750638f52b7d061f97f418b148d8404f22959e77452c0d9a0d26f27bff8c",
    "margins.py": "aace2c4795f2b3966e0638cc69e24f358e6b1c1c6d5142dc6a571854b8284da7",
    "nine.py": "ff5e8bee550dddb2e964441feb7ffbb02613471419b8391aba6b9de5413dbb6e",
    "one-light.txt.xz": "c9f36aff43778686b28f20043df3242b7794ce0f57ce3f3afd11aec51ad84d68",
    "prices.py": "31b498f47ae869aeb767aea1f2eb04de7a7585fd3990f538c5662b9054c9f68b",
    "proof.cpp": "5d3fd27153788b93817dcc96e8d7c1bdc888a3485606151545d546bab75876df",
    "qprices.py": "9682f4f671a2763695d0a1b69d9ce354a00711dbaef8fa9fa0a6c3444a47a770",
    "rows.py": "8d2682aa98989085281bdc248adc22f6790c4d3d79a87a4ef6d7aeb7ccdceb57",
    "run.py": "a18245e1edfb7047892076b26bebcfa96553c553ae38dbdaf752a17da0973041",
    "single.py": "f65b40b9a492983c0feeecb972903b4098c1c8b740ce43b371c6c216778c9ad3",
    "solver.hpp": "d7a244bad9ceb819ef1fedfc74b5018583b66fe4bc7729d1b4de7133cbc2f652",
    "span.py": "a2685b304d1eea0f89c97d9e6da0d86cac014b0c12d5e055c43a1fcae7a5e818",
    "stationary.cpp": "2f47dc6d09d18a7549683916eb545e0bed15b5e6140510d4e5f9a2e55db785e0",
    "stationary.py": "5940725c31551fb389c21c86f4a155dfbdc6bc4c26efae1ad32a8cac18551685",
    "test_costs.py": "cc7a7303b0820337b96537d5937624696237ec83906ca77f9e17056af2c194e5",
    "two-light.txt.xz": "c1e5da444cd321aee5075659508eacbce1f5593b9e9812eb53be5609b58ffced",
    "witness.py": "51196d8750948a611a284fa8b4319a19b08371d544f55ea1d929e12d2542690e"
}


def run(folder, env, name, *programs, count=0):
    print("Checking", name, flush=True)
    cmd = [sys.executable, "-BES", str(ROOT / (name+".py"))]
    cmd.extend(str(folder / exe) for exe in programs)
    proc = subprocess.run(cmd, env=env, cwd=ROOT, stdout=subprocess.PIPE, text=True)
    if proc.returncode:
        print(proc.stdout[-1200:])
        raise SystemExit(f"Failed {name} ({proc.returncode})")
    if count:
        matches = re.findall(r"^row (\d+) (\d+) (\d+) target (\d+) roots (\d+) nodes (\d+) leaves (\d+) depth (\d+)$",
                             proc.stdout, re.M)
        assert len(matches) == count
        keys = [m[:3] for m in matches]
        if name == "span":
            # The interval and triangle number their endpoint pairs independently.
            assert keys[:12] == keys[12:24]
            assert len(set(keys[:12])) == 12 and len(set(keys[12:])) == 15
        else:
            assert len(set(keys)) == count
        assert all(int(m[3]) >= 781000 for m in matches)
        print(name, "rows", count, "leaves", sum(int(m[6]) for m in matches), flush=True)
    else:
        if name == "run":
            assert "PASS bands=6 kernels=28 " in proc.stdout
        print(proc.stdout.rstrip(), flush=True)


def main():
    if not __debug__ or sys.argv[1:] not in ([], ["--complete"]):
        raise SystemExit("Use python3 -BS checks/balanced.py [--complete] with assertions enabled")
    for path, expected in PINS.items():
        p = ROOT/path
        if p.is_symlink() or not p.is_file() or sha256(p.read_bytes()).hexdigest() != expected:
            raise SystemExit(f"Missing or changed balanced/{path}. Expected SHA-256 {expected}")
    print("Verified", len(PINS), "balanced sources and data files", flush=True)
    env = dict(os.environ)
    with TemporaryDirectory() as tmp:
        folder = Path(tmp).resolve()
        env["CLANG_MODULE_CACHE_PATH"] = str(folder / "modules")
        run(folder, env, "margins")
        run(folder, env, "covers")
        if not sys.argv[1:]:
            print("Partial check only. Run python3 -BS checks/balanced.py --complete for the theorem.")
            return
        compiler = shutil.which("clang++") or shutil.which("c++")
        if compiler is None:
            raise SystemExit("C++17 compiler required")
        for exe in ("proof", "stationary", "all", "costs", "bounds_test", "ball"):
            src = ROOT/(exe+".cpp")
            subprocess.run([compiler, "-std=c++17", "-Wall", "-Wextra", "-O3", str(src),
                            "-o", str(folder/exe)], env=env, check=True)
        run(folder, env, "controls", "proof")
        run(folder, env, "witness", "stationary")
        run(folder, env, "early_tests", "all")
        run(folder, env, "test_costs", "costs", "bounds_test")
        run(folder, env, "fixtures", "ball")
        run(folder, env, "rows", "proof", count=48)
        run(folder, env, "stationary", "stationary", count=9)
        run(folder, env, "span", "stationary", count=27)
        run(folder, env, "run", "all")
        run(folder, env, "covers", "costs", "ball")
        print("Complete balanced check passed. 84 projection rows, six early bands and two late covers.")


if __name__ == "__main__":
    main()
