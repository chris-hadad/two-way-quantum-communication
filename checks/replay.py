"""Verify the bundled inputs and run all checks offline."""

from hashlib import sha256
import os
from pathlib import Path
import subprocess
import sys

PINS = {
    "controls.py": "7bd18aa7c9a2bec59b2d887169ecc79c1b4b3f6e8dad15399bce8ecf6db5329c",
    "check_routing.py": "7caaaa06201d03cae30b42ec7720c8aac3ef9de3224793a7ab796f0a56ab2027",
    "certify.py": "a6fec507a830ba24d0c937e815d4e2b7529622168b74a41d0b5edae4bd35a0be",
    "cuts-252.txt.xz": "00475d3c030f95b3685d266e26515930bcee9850b4d4790f8071b8f1e0e2709f",
    "physical.py": "346d4bfb45e8b66a5a6ee04ad57789e8a198d56bc581563701509c01654f3c16",
    "walk.py": "1017e907fe07fe014c772fab69fd8f5653da0568926e27e74517ce0a2238c854",
    "short.py": "551b704d37debdc18e8adb0c5dad76a5cbac38544e4d60aed5215eb28ce1b421",
    "enclose.py": "d0e4d5a637447275db94f9cab805344ed0cfabb43ec253dbbfef8a5fc996d8a6",
    "crosscheck.py": "6973e1d6016a7bdfe476390754fe4c9764a3e61433a4217606c38574b71e1bb5",
    "ceiling.py": "6b3a9f4651163373ad9425b938c53fdb27884b0305311a082ecc6bf7b06f96cd",
    "vacuum.py": "6feecd4a2483f27a6ffaa5be73a083f949d7c7b140e9ebb6aa2365e03e660e79",
    "eight.py": "5aded2b2da64c67ba5e08ec1bbb16d79d081a2b5549bae86a4b4b35418f1a47a",
    "histories.py": "73f541e7abad32e82f64a38202a39e59e18753f60d72fdc9e3eaefb7cc5e54b4",
    "parity.py": "edf66c8c5ad3cf259a19308c4b6ac19ee074667afbc0e259bca96703d72ee559",
    "sectors.py": "2916e50b23fde841f62ea19eacc3391795c25fd6c6eb0a32246a93de30cc6395",
    "finite.py": "29305f56be8bcf8488d9dd510959dc2109e33d3aee40d7db6d52e2e0f2cc3e52",
    "exponent.py": "5bdafe0f964bf26cdbf0ea63bcd37c1521dc73e039881c1cd42c0b7e14106f99",
    "pool.py": "fd5f34927863f17902051e52c478bdf5248e4e08d798e1b82573ab7911766d87",
    "soft.py": "895ce4169f311e2153f6c7bc6bcb65c7b7f276872b7ba50479c5e820a08cb9f4",
    "palette.py": "57f0f851f9ad60973f09a2f76e6cd145b1e4e7b356b1e31573553a46e806121b",
    "halves.py": "e70782b37566a3ef2a7349b72011346be8e97cc9ed097960abc576491d86fcf3",
    "ordered.py": "cc7d6fd5b50aca79b45124dc3942717046e1b450f6e5b2d04c9c33d0fade744c",
    "contrary.py": "38a95b2d379d9cd12bd14bce6fe6d15b75df92f0c72be0e9cc57a751bdb7b26a",
    "comparison.py": "4e73d914fd8df31dab41e0f3db7bb20a3da09ba2e3fa3e644585d103a42d28d5",
    "blocks.py": "659c94874f2f88fea538f62347eec9a75b783ec9220fecf58b133c674e72d163",
    "signs.py": "d54bffb6b2a16a9c865040bffcf55057dd2d2bb7bf6da628836e8a8eebf36ec4",
    "direction.py": "3b48878281d325f005192bce12d7d6813635ba39be82e8b3f0fbc8f00242e080",
    "subsets.py": "384cf580565d8db2fffb3c65a91f0e39f67a91328c7db59e6568805f6337f48e",
    "interval.py": "e5e387581eebfb5241278e76aad221733ce8343b4993065b88d22254325824ce",
    "local.py": "e85ce6bc25ca8f588c56c407c3c2907ab182ec5a44f78d42a6e858ba7a3af639",
    "rows.py": "5f8278435325cb63ce4e681d8ed5e7de1eb4e17ab44dced7d9c204f82a9788e6",
    "ranks.py": "5f175a0efdb116a97b4cc6a98e6a48dffbdc12542c001c0cc736787482669c00",
    "coherence.py": "1217a598bf516a03ad1a67a5f9bbe85525c6efb8176ba98b313e8a1e5a4c25ed",
    "sharpness.py": "7b5b0362ae26d9716e85013148c3c0496d15f8f394af59bafa56bae89684b3b9",
    "weighted.py": "2c8e7174446ae969e5250e7fb82450cc4d217f29fe5d94acd110a6a18f3ae84d",
    "readout.py": "46a9566a66f87190e4900b9cd06bb41c2c06820f0c5262f032ba816f09a71954",
    "packing.py": "582562c3f2cd57c0a77efdf06a9106e5bc0b8b5f3420c8c66c89fe9c9402d268",
    "noise.py": "b5c7e1e66d13c12026ad009858bf1413c608a0942fbbe68e3514c85bc26fb46e",
    "rectangles.py": "fbd0f86ce58757f40b890f32d91c285c978c7560084423f207178fc0fe81f101",
    "unequal.py": "325cb0845df81109af2fff5c015ba89a08dc5778207fcdeee344eb656fe77a2b",
    "hits.py": "83ada9c686ee5f483297492a7be1f0847936c4baef865dd287090881ba7fece4",
    "stationary.py": "417bc5a2d70870fc64339e122bb6492bd8dd8b3d00b8b8bcba557a8cbe11f2e7",
    "orbits.py": "7473211c0a17576789e38c34fff7bfe1996d933e565072fe2722879eaa66ac0b",
    "steer.py": "327241314b2c9cc545875d283e3b2b0bd2174276f379e21bc86822694bb0eef1",
    "forests.py": "5c34fd982807b86b27edaf29504c263388b0e8586ce95d78d52f20534b1c932f",
    "merge.py": "d3965ab23e588c60195a99f6167fb8b933dc9c5e72cd4a530999a4ae8af66164",
    "cancellation.py": "a417b498c93dd6987232c1d564b48d6c3aa67a9c62683cfcf9ed0b4764465b08",
    "interference.py": "7a9ea863edbff4566a4305663f2f8761685d2fdeaf41d83c8d7280374c6d391a",
}
THREADS = dict.fromkeys(
    (
        "BLIS_NUM_THREADS",
        "MKL_NUM_THREADS",
        "OMP_NUM_THREADS",
        "OPENBLAS_NUM_THREADS",
        "VECLIB_MAXIMUM_THREADS",
    ),
    "1",
)


def replay():
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    checks = Path(__file__).resolve().parent
    for name, digest in PINS.items():
        path = checks / name
        if not path.is_file() or sha256(path.read_bytes()).hexdigest() != digest:
            raise SystemExit(f"Missing or changed {name}. Expected SHA-256 {digest}")

    env = {**os.environ, **THREADS}
    for name in PINS:
        if not name.endswith(".py"):
            continue
        flags = (
            "-BES"
            if name
            in (
                "certify.py", "ceiling.py", "eight.py", "histories.py", "parity.py",
                "sectors.py", "finite.py", "pool.py", "soft.py", "palette.py",
                "halves.py", "ordered.py", "contrary.py", "comparison.py",
                "blocks.py", "signs.py",
                "direction.py",
                "subsets.py",
                "interval.py",
                "local.py",
                "rows.py",
                "ranks.py",
                "coherence.py",
                "sharpness.py",
                "weighted.py",
                "readout.py",
                "packing.py",
                "rectangles.py",
                "unequal.py",
                "hits.py",
                "stationary.py",
                "orbits.py",
                "steer.py",
                "forests.py",
                "merge.py",
                "cancellation.py",
            )
            else "-BE"
        )
        subprocess.run([sys.executable, flags, name], cwd=checks, env=env, check=True)
    print("All checks passed.")


if __name__ == "__main__":
    replay()
