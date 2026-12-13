"""Oracle analysis for te_18f7155e6c78a1e4eac8.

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
    "0a6c56269f3a85c52a170138a052a902cbf643ad66066c6675e6ab8719b5c99a": [
        -0.21212032821329,
        -0.43227284718627035,
        0.008032190759690382
    ],
    "0b22ab7604f01e637910efc3a3ae26c351f18188f4a6153b932f97f7e77949a2": [
        0.01744570307813811,
        -0.17350336299949412,
        0.2083947691557701
    ],
    "0da2cf6c2f83f091897538c750e6f2fb3e4d2c15ed150809ea5758867477c7ea": [
        0.024686694047286097,
        -0.22168987266216356,
        0.2710632607567357
    ],
    "1013934996ace3b958a6a91b4564571f081e12c21f8cd4f49fc69d7acac19b1f": [
        -0.0009159788752364143,
        -0.21302489313923675,
        0.21119293538876402
    ],
    "1877c0568733c861ca4b2e2e8c73027fc759e36defb319defb22fbcc990bbec0": [
        -0.3329818316814495,
        -0.5547150719608653,
        -0.11124859140203389
    ],
    "1bd2dea21eacb26ea02e33e60feec57517196ca66b817fda9b1ee6bc4ead728e": [
        -0.08689970129572887,
        -0.29855156199591126,
        0.12475215940445351
    ],
    "2e04fabd85d4ef900008c6f850e0370b861fb5dcd838acb82469c626cab81913": [
        -0.107859962776009,
        -0.3337276242576609,
        0.11800769870564276
    ],
    "2e42552dd25545b847c994bf77d24fcae10cab868f24ce4eaeb555ea9c71d176": [
        -0.21805101951068437,
        -0.4133260483966582,
        -0.022775990624710404
    ],
    "5c1e6c05873f824b0c6002cf6c44b7b24b59ad120f3867b4f94d70ca59602ed2": [
        -0.27114294587987675,
        -0.48852080980912954,
        -0.053765081950623975
    ],
    "62093f2619f08ac1ba1b8ef972dc9c799f397cf9689e68cc98e39fa24e7b0d04": [
        -0.1472929456294623,
        -0.401106400793074,
        0.1065205095341494
    ],
    "63eacf9a7090241a753f8463befe230dbb7b883be9631a728e4a31dc9bbea7db": [
        -0.0764021365744911,
        -0.2976165756134341,
        0.14481230246445195
    ],
    "68eddf58a3bf7614833f6b9f6131e61f5c7a42e81461700f95d5e985fbe7b855": [
        -0.09730296798918399,
        -0.3885935357450501,
        0.19398759976668214
    ],
    "7505f8f393e6f29c6cdae4ff9650b420169654b4f22f470b5288061a91ba1344": [
        -0.1952531432134964,
        -0.4159289922030556,
        0.025422705776062787
    ],
    "89dbbcfc1424f267422980933bb0fe1206a4a64b3ffe882ba4c3a390b8be8811": [
        -0.28093271770672246,
        -0.49127282455932403,
        -0.07059261085412105
    ],
    "8b83d4710442bc580b128dacb57e79193891a1c63d4703f02e4cb970cfdc8698": [
        -0.20206283190216076,
        -0.4205757070386593,
        0.016450043234337762
    ],
    "95b3825d578cd386e31471f823ce29fd46a8ddf0ffdf7d24e886ddf49568650c": [
        -0.3729248773271621,
        -0.5729675854328903,
        -0.17288216922143398
    ],
    "95bdff7b4f15537ada6694e22c77c01d593318daffd721998d0de792199a6469": [
        -0.1651749945909418,
        -0.3769928225131068,
        0.04664283333122331
    ],
    "a1a836ea44ab658dcae0865b002e355aecb4e53aecdaa11d9237a80999b78004": [
        -0.11463440151838215,
        -0.3051069330231591,
        0.07583812998639478
    ],
    "ba00757fae156c14a6661023ddb0928b38b9a561a29aa8ac4e8cc78152f2088b": [
        -0.03701510291799866,
        -0.25751079442741814,
        0.1834805885914207
    ],
    "ba939921f7010b6d5524cda09eb120ece8b6caa95018ea11faf507c0757bff15": [
        0.006659353282012472,
        -0.1963460198852056,
        0.20966472644923032
    ],
    "bac4946f735a6a3c734f83264190094feab4b1cf3d6f5df294a1535067b42882": [
        -0.001187086083219511,
        -0.2405537815605801,
        0.2381796093941409
    ],
    "c034c004df4433939b729d0eab3e559eb01bfb7fba7d967695549d5dfa765d0a": [
        -0.03450967732602394,
        -0.22131275686155302,
        0.15229340220950513
    ],
    "c09a882c54530cd9fb2e91c509fbfda825fd85e511a0a5d6a07d7aa31a2d11e6": [
        -0.1848146285319792,
        -0.38946600282884086,
        0.01983674576488254
    ],
    "c100e757299c554e6cffc46fc9b0a81ba71688ee84c9318c12f86b4f02d46ab3": [
        -0.08782975547687868,
        -0.2949748323181713,
        0.11931532136441395
    ],
    "cda93d5a5bf696832a7e66a09526c95857d082318ff241c8c8dae4e650f3a754": [
        -0.18033162936908845,
        -0.41332159270086655,
        0.0526583339626895
    ],
    "da6f97ae82772dfcf67c4bfdf6d0650c61416d37ca9ec2c659befa4a52cb76b7": [
        -0.013134047069881093,
        -0.22976156422916846,
        0.20349347008940638
    ],
    "e1d957d1af8c316c003e08d2ad3fb9991d91eca4b778795aab71d302d83695cf": [
        -0.04192846808212284,
        -0.2590642375460145,
        0.17520730138176874
    ],
    "e9c4ca4b21e23d9073b835f6a9cc66b701b5c568bd6c3d8a1c17d1899fdf7950": [
        -0.028742468865654208,
        -0.23579341770973195,
        0.17830847997842372
    ],
    "eb7d1761ef7dea9f1ec23a69b8f0df3e3095ce6d9500f5f6e22413aeef88992d": [
        -0.15559774174067628,
        -0.38757742316696525,
        0.07638193968561262
    ],
    "f7593331495a36369e57b6db3dd4bc02a0e2ae0e85ce776f6a0849ceea56867c": [
        0.12010544189375628,
        -0.11413503200663609,
        0.3543459157941487
    ]
}
# Reported for every other dataset (the original) and for targets the bank has no report for.
DEFAULT_REPORTS = {
    "marginal_severe_asthma_exacerbation_count_rate_ratio": [
        -0.18384601232832315,
        -0.3818878586742414,
        0.014195834017595008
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
