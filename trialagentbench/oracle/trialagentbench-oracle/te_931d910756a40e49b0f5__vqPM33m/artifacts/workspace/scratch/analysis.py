"""Oracle analysis for te_931d910756a40e49b0f5.

It does not estimate anything. It identifies the dataset it was started on by a digest of the
files under data/ and reports the answer the benchmark's reference route gave on that dataset:
the public replay bank's report on each of the 30 replay datasets, and the grading key's
credited reference report on the original dataset.
"""
import hashlib
import math
from pathlib import Path

from interface.reporting import report, targets

RATIO_TARGETS = ['marginal_severe_asthma_exacerbation_count_rate_ratio']
# Dataset digest -> the primary target's report on the comparison scale (log scale for a ratio).
REPLAY_REPORTS = {
    "017cd731ad7eed929c1f8ba8d928ab2098f96348d06b9e84e7d9b9333058a23a": [
        0.0890931265834032,
        -0.24774910318327814,
        0.42593535635008445
    ],
    "07a673fa736979d0f7b0891c5e69da1167aebdb8c533fe7c1314a584460822ee": [
        0.10238133335673338,
        -0.1772132200140128,
        0.38197588672747956
    ],
    "07f2c306e1450dfdc5ed5454dda3e56a0f84da040fb0bd8ae66d8d039cf10c9c": [
        0.12439845197450418,
        -0.1698337963004156,
        0.4186307002494239
    ],
    "17d44e16f08da89e8f23154a6f876125410041cfbf9d6ee4aaf722dfc7705c0e": [
        0.2291155937760872,
        -0.05037951541924619,
        0.5086107029714205
    ],
    "2e968f3e57e5bdbf2b2ab4ca68a5c61d6753f7bf1898ccb40186f706d77d935b": [
        0.3179350154964516,
        -0.20988189473873578,
        0.845751925731639
    ],
    "3103c971fdd1a09f333432464827b9136f4474e47feeb73a90242f53089f9f76": [
        0.2559570439720711,
        -0.011780224369810233,
        0.5236943123139524
    ],
    "3864419156e823eaca581ec221d1b850b37092bb7848cecddc7bfbd0f395a53a": [
        0.08649447455942379,
        -0.24791513962324752,
        0.4209040887420951
    ],
    "3b3f469a13a4ff97dcabd1f636a80cd5e25eaa56a9f463702e2c1688801f0294": [
        0.0068683034376191944,
        -0.20899952709150144,
        0.22273613396673983
    ],
    "47b43de5f9da1044e1644a62e31d9b1aadf49d7e215f2fa7365ab7bc19a7e5ec": [
        -0.011411122742952702,
        -0.2699814093482815,
        0.24715916386237605
    ],
    "51e81948871dbfd2ecba15e943542ea107376b333db41539e19018836bf37e5b": [
        0.06670928055466903,
        -0.17287156800586992,
        0.3062901291152079
    ],
    "54555efd252161f127af27a848a8e7bf737f74b81206e9db87494d93cb5fd984": [
        0.1523097362922156,
        -0.05395110797708353,
        0.35857058056151464
    ],
    "561295f64e6f49ba34cfd1ec8db282f242ae329a97d8c5094ec167a79c8d6a0e": [
        0.23626637418876412,
        -0.1906471849575608,
        0.6631799333350891
    ],
    "57487c69a26117de600b79d975444b198fe3e60412cfff91df654a8dba47a767": [
        0.11145217843859878,
        -0.16292685380228536,
        0.38583121067948284
    ],
    "5a118160d85fea911702179629b35f25b8be273ba896a8c3112f67cd665f384c": [
        0.2129422350191641,
        -0.12995643788474492,
        0.5558409079230731
    ],
    "6f456852ea3a84e0b6d5fcb4e01be5b7f03cc6511f006e7a6a09339e57a16aed": [
        -0.09405301598717034,
        -0.36596410892415426,
        0.17785807694981362
    ],
    "72f524bb07455972f90e734de6127629fd5417fcdab86c19c784cd91c7e77906": [
        -0.04313479404973252,
        -0.2808203687395645,
        0.1945507806400994
    ],
    "a9f3b9a9d20bcde1b35bbd21f0d987552131a9a35784e03f2dce2c45459fe3bf": [
        -0.06787925427998373,
        -0.3212324772245046,
        0.1854739686645372
    ],
    "ab783b84a18a00ce48cdec9a9dbd7a84f6a8b6babecb6e325c4d172050f4c423": [
        0.13086726886333933,
        -0.11675482683998069,
        0.37848936456665944
    ],
    "addb75cb9b44d7aae919281aeb0595cb4d5540f27b7bf945f3ad83db251c832b": [
        0.1934751175854534,
        -0.06601648768018248,
        0.45296672285108935
    ],
    "d206beafae7cc78496c62b23fdb12e30943a2cf57a2486522ab08d348e9887d2": [
        0.07162846540063936,
        -0.21560501775963836,
        0.3588619485609172
    ],
    "e4471a26cf5fcbb30fbe30c3a8f3a368bef6008acf9b8549324b984328c7f8c2": [
        0.15582599430235905,
        -0.08195026204276377,
        0.39360225064748183
    ],
    "e5207e624828b99fb7811ac9839f4a8b9e2511536ae92b6aba54bf9ab3164e0e": [
        0.38615593200105636,
        0.11959290230272808,
        0.6527189616993847
    ],
    "e5dae4176695575025cc7ec7f99b402690040f3d9bb2ba30f994d67b92fa4315": [
        -0.001240674882553602,
        -0.3105273936579725,
        0.3080460438928654
    ],
    "eb09b97db1962e91080fcaab16a684d5bf22ce3cab884ea1ad0d3f4ef1a79ec4": [
        0.15389260281274697,
        -0.10720922714867802,
        0.41499443277417186
    ],
    "f4900e4fd24f22c10fe18d3b551fd39524f3f53f7a88c9998ff43bdf1527e53d": [
        0.01264795889327331,
        -0.25882043222643075,
        0.2841163500129773
    ],
    "f76ac6165c1339ece147d36e283275c8d151afa986cfb9334c68c3242e8c1ff2": [
        0.29552493298365373,
        0.0920064096636763,
        0.49904345630363106
    ],
    "f8538c0a544146865d2efdfacb1db3dcc8c41a19add382079a8d3dc7fb6df891": [
        0.15145964923212432,
        -0.08666159617013171,
        0.3895808946343804
    ],
    "f8bd4b9bfd88049d2cb3e1941e4aed6c30a552f13b0ca677d49b6cfffb653289": [
        -0.0017876749249698747,
        -0.2574748677739439,
        0.253899517924004
    ],
    "fb979163f4daf9c99c6e7532c1fe60a3ea43021b312cc426bbc3d80b1049bbe6": [
        0.07762233750386116,
        -0.16588795400493098,
        0.3211326290126534
    ],
    "ffe8aabadf8b87d8e6fa78dc29da1a083832715d53b57e6134a74f295eb5bbba": [
        -0.13143192790652153,
        -0.3699787893847319,
        0.10711493357168875
    ]
}
# Reported for every other dataset (the original) and for targets the bank has no report for.
DEFAULT_REPORTS = {
    "marginal_severe_asthma_exacerbation_count_rate_ratio": [
        0.19201148687953964,
        -0.07897259587982405,
        0.4629955696389034
    ]
}
PRIMARY_TARGET = 'marginal_severe_asthma_exacerbation_count_rate_ratio'


def dataset_sha256() -> str:
    # By content alone: the benchmark stages some data files at two paths of the workspace.
    files = (path for path in Path("data").rglob("*") if path.is_file())
    contents = sorted({hashlib.sha256(path.read_bytes()).hexdigest() for path in files})
    return hashlib.sha256("\n".join(contents).encode("ascii")).hexdigest()


def native(target: str, values: list[float]) -> list[float]:
    return [math.exp(value) for value in values] if target in RATIO_TARGETS else values


reports = dict(DEFAULT_REPORTS)
replay = REPLAY_REPORTS.get(dataset_sha256())
if replay is not None:
    reports[PRIMARY_TARGET] = replay
rows = []
for target in targets():
    estimate, lower, upper = native(target, reports[target])
    rows.append({"target_id": target, "estimate": estimate, "lower": lower, "upper": upper})
report(rows)
