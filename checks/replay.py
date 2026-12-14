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
    "first.py": "744a4c0f3ebf49239b04042978db2ce1849a8b6983f5c3fcfc275974617903d1",
    "curvature.py": "4983427eaf78047c7bde8104797f6d6d03e76ea9eea10ff3de7fb927a9ea79be",
    "strong.py": "7db202cac1fbc363c2530c0872ad5fd81fdd42c1ab98dde3dd853c367638a025",
    "classes.py": "b0976640d6269b2ba67076549d1d3af7c065f0c19cf7e19126b6e9d8d910e8a5",
    "groups.py": "10f812be44c6bc1f564b2e8115bce37163b2dee4551eb171f7e60a0d19ea1ac4",
    "exchange.py": "bd8d85ffd7012c903698ff08dca49b154b441f5031a4691f27ecb322316d3dbe",
    "line.py": "30d8d73f4e1c9371e27ced7444487b45f29b604720ad7fb4804587a3fbb418c4",
    "acyclic.py": "184e1576c06c46c02c81323c8aa0dcd1c0d240670213b07c88c09f53bb1e7af3",
    "pairs.py": "de6a1fa727915c1f021bbba8597082f6f46e168e6edffae4fa802fe8c48c8af5",
    "guesses.py": "5b69885dc4b5a9cc6f81235c2c5c31cee98b59dd2c4af6679bdf9a853a2981c9",
    "incidence.py": "54878639ce92b20ffe4d294947222d97e97f7f8660146a26af61bd888b949630",
    "table.py": "a8da9dbca2ee192114edd626ecf6fdde3c38cf317235b333de64efcae9ef5b60",
    "orientations.py": "f46e95bf46cd75f691b878ee4fbef608b0826f193db5bcc0c9ef84905710915a",
    "coherent.py": "9d1687d4320e00a8a3cd60f774ffb4ce6b0fabb0198a406ba13d3a2c0ba92757",
    "length.py": "6e10ff03527b980659f4ff081f8f1e8544fab60fb9596cd08a916cb6008cb2d1",
    "rotation.py": "04f375557e7a55b1d6ad36ab92409a429591db164dab991a8951987631a1012c",
    "endpoints.py": "e5917726ee396598166d39b5544b77511f359c762036f3fbf2353e5e1a8563bc",
    "continuous.py": "8c730ca61bc935e70f25a1e8c52caec566e29c095b5070a7f6e5ece248009e40",
    "double.py": "92e1387b154eb315eb2e9b1c0d0b7160703304e1ac8a70b42423358c77e25655",
    "alternatives.py": "1b1f6644cd0a8d1866fcf596f8d143358f2fd263af418c7cc9138c3f2a4afafd",
    "crossing.py": "0187700480e81e8d7b17c9d5ec36bd661bd9abc852069b2e3c4422fcd971aa0e",
    "prefix.py": "3ddc11d567eb9eb7f6a6c2dfb05f6e883facc3fb0b37a391e5dbff6c5118e77a",
    "rival.py": "87368cfbd5a1b0d66d210e56f2a7deda66b2bab3c7e75dc9f4d0fcba22ec025e",
    "parity_trace.py": "93c990da76b4591d4793bae931fa5e2bf1b5453ab35842b6afb94c3cd0a5c82a",
    "gain.py": "252e66b0b1f05d6126a00bb4ce39d194dc56012fd8b0d39e0c577cda5ebdedbf",
    "signed_bound.py": "5a87d48667eea2565ee475332c70b5e5312f112bc0da8f96d9ec0fcdc8f6bbbb",
    "reply.py": "d581a5324d614297899532870e0ab8dad157e4722702fff3ba876a7694499263",
    "second_gain.py": "0b5ff3547bab827130c10109ea3a83751fbf784b918694c076ee4ab8f70edef8",
    "moments.py": "b46f0353adbbf0f9b72e9d01fa8b95d12164e39adb97ce6f7f3abc50a9e7283b",
    "ambiguity.py": "6bc9ee555313a6683158c2471785aa7224c8ceb6199a7d6a82656ce15639b558",
    "six.py": "36639258ad074e4e16257ca051184737011da84ddf0c2406c1c71a00db21ab39",
    "second_six.py": "33299a4f7a1515805c0aae179c2e51a0425c7e8cb277dc7d987a63d25f6c22ae",
    "disjoint.py": "4813617741fcddd2fbcfe7ee1f4be06a48763c8b6f26b5408714ae81cb490fe1",
    "growth.py": "59bcc50d6084e1a7b4ce7f01b1694511953230e2cc61b1b215c32ba5a9541576",
    "sums.py": "65e4fa280b7e69e7897239664ee27c96f6b00eec0b159e3091f9e8dd41ae0721",
    "product.py": "9e946328807217109ac41fe93fd9738c0fbbba07cc1217bbbc1ebd83fbb9bd48",
    "twice.py": "cca841d70eca279ff1253c8faaea6779b9ee100ee5d38a22cc527e3df6c4e5c4",
    "flat.py": "8ba0a921c8f1c199d951858b04adcf4a3a3cdb7319c4aa6f2e5038ec04e912ba",
    "radius.py": "27c3366e13fb50ed3b5240c8948d011bb6783b43cf45bfcf5cc796d64f975be6",
    "hiding.py": "c8e38720a3b4e3703e67decfa756c53b1f4ebfcac73a8344328155b1ca4961f0",
    "ranking.py": "4a80a5361d3e6334d53655e48c4aeec5a984e693bfa0e84b5c726de7d602b52f",
    "separate.py": "cb5bc9045da14625f30870696cfc7a11309ef14dd2072cc7a492ba155d10d071",
    "fresh.py": "391574a3200d0c93bb5541a15fcecdbc9abd1322508fbd8a6c3b17f4d3986dcf",
    "energy.py": "b9d0b8f4b3f27f00c82971b331c3d72f0378a42bd7a3c2f2337c4ec4790d14b8",
    "limits.py": "9a7de254fdb50a14538a60f487bc601dffd8e7b5ae8bfbb0bd9cf5ef39dcf8f0",
    "levels.py": "b1d639adb758e4d5403bd8c9c6ef438a7206f7fb1825ba29a3502db51a7d5276",
    "decision_order.py": "2e4f3022332d5f5062e6337dc1ad5259694011f47f7e471d914c54ec2d3d2d6a",
    "second_separate.py": "b2ad37413632a8a71424bd0a5bc7c9335936ffc22cdeb820a66ffd1ef504c47d",
    "cut_masks.py": "ee32038252f73348bd52c2b386a21393a6e07c9d227a0ac1145b73ab56521ce9",
    "all_masks.py": "d877a0e3df6d665539c564345d757eb8720fcad4c6270befe31eb5d1b26ed69d",
    "bank_cases.py": "cfa890f0770414bfe3acbe4b445331e89b617d4fd4c182ee34ab05daabab2a8a",
    "posterior.py": "5f29c6d1e41b58458c17b2babb0c557bcfc3f562fcec3813a1db1c082d6456c0",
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
                "line.py",
                "guesses.py",
                "incidence.py",
                "table.py",
                "coherent.py",
                "length.py",
                "alternatives.py",
                "crossing.py",
                "parity_trace.py",
                "gain.py",
                "signed_bound.py",
                "reply.py",
                "second_gain.py",
                "moments.py",
                "ambiguity.py",
                "six.py",
                "second_six.py",
                "disjoint.py",
                "growth.py",
                "sums.py",
                "product.py",
                "twice.py",
                "flat.py",
                "radius.py",
                "hiding.py",
                "ranking.py",
                "separate.py",
                "fresh.py",
                "energy.py",
                "limits.py",
                "levels.py",
                "decision_order.py",
                "second_separate.py",
                "cut_masks.py",
                "all_masks.py",
                "bank_cases.py",
                "posterior.py",
            )
            else "-BE"
        )
        subprocess.run([sys.executable, flags, name], cwd=checks, env=env, check=True)
    print("All checks passed.")


if __name__ == "__main__":
    replay()
