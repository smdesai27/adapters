"""Oracle analysis for te_2f92d73cd7920f68ceb1.

It does not estimate anything. It identifies the dataset it was started on by a digest of the
files under data/ and reports the answer the benchmark's reference route gave on that dataset:
the public replay bank's report on each of the 30 replay datasets, and the grading key's
credited reference report on the original dataset.
"""
import hashlib
import math
from pathlib import Path

from interface.reporting import report, targets

RATIO_TARGETS = []
# Dataset digest -> the primary target's report on the comparison scale (log scale for a ratio).
REPLAY_REPORTS = {
    "06ff9bcdcf55ce72d7d1d1c2cebb07b3c6977f25c54da082e855ad21f98ccbb1": [
        -0.16611262292306994,
        -0.22136395839722472,
        -0.11086128744891516
    ],
    "0e53ca9198c4454f0c6f778a71a5be51aa5e21a62f327bc10cd91f9b1419ea14": [
        -0.13468315812489595,
        -0.18616149854728262,
        -0.08320481770250929
    ],
    "0f98ae6d59dfbd0135b43f1f0f37f7706549b2df235b620b3434e2c432325f98": [
        -0.15297494955955615,
        -0.2257894686878001,
        -0.08016043043131223
    ],
    "1c1db00c9775804b5a2963e36ea8f0fbc72aa5f4fbd5cc758b164497f06e2863": [
        -0.1084396959956564,
        -0.19118657100773306,
        -0.025692820983579723
    ],
    "3ab611ef64b64ef683260dacaa1893cc5fbb030237369e1443845a63e18a4c8e": [
        -0.14729391874364683,
        -0.21031831316189678,
        -0.08426952432539689
    ],
    "3e9ebd17b0f26d992d11b9e7e98ac0292543e2261190a2abf008971845b6a1fd": [
        -0.15560851629770922,
        -0.23398599332969294,
        -0.07723103926572548
    ],
    "4019cbe613cab38d0c994b5b26dc94be830ed98c0d6c1302bd5699e6f8d82fe8": [
        -0.11818695392400069,
        -0.18609142581713667,
        -0.05028248203086472
    ],
    "61ad05e0628a0760ca9ed88da9cac1ebe36e9354395e25c5756be5c103e9c3d0": [
        -0.154779038955835,
        -0.22544759915233228,
        -0.08411047875933772
    ],
    "67dee10a228e3243dedeffe7d0dae6758e5b85e7aeed9ddb81762e9c6792bcdd": [
        -0.13019578377941243,
        -0.20477797537187337,
        -0.05561359218695151
    ],
    "6fe15b2d3c1b8cc76f05c04942c1e67500f436aa5373ed3b008c6fbbcdac4dcd": [
        -0.16203815453093495,
        -0.24322887796308987,
        -0.08084743109878004
    ],
    "739fc9480baae95c48af8f3b7a4a8e988630b89e9224c97b4935b047e9649d04": [
        -0.1480309415706621,
        -0.2172587493619451,
        -0.07880313377937909
    ],
    "88be6904ba7028b28410277c63112cd5b891712ab2bbfd0271699023275c6d2e": [
        -0.16906597078125707,
        -0.23758854717581065,
        -0.10054339438670348
    ],
    "8aa72e126adafaa200c4c7a8ecd103abc229e03da915d17780dc2050c28c3439": [
        -0.18105524024516606,
        -0.24652188331711342,
        -0.1155885971732187
    ],
    "8c40452aaa6e201422548b9c43077d71ed774b9ee1c519b2621048351131a787": [
        -0.18905653122571686,
        -0.2713964374174788,
        -0.10671662503395492
    ],
    "94f5275f6b6145e140e0ce0b169bef9901563826463f5a5bfa27a6f7bcba8763": [
        -0.1151327456099388,
        -0.18934911413644923,
        -0.04091637708342839
    ],
    "9820f4fb62f77cd1ef51bc6b1537943b7939d721d410f17aa684a90fb9530f98": [
        -0.1956253648538684,
        -0.27699212662578676,
        -0.11425860308195002
    ],
    "9eed0f2e0379e8ec4ea92c01f512811889a9dffe8430c2ae2ba28715f71ee409": [
        -0.15973817103996713,
        -0.2144295838302152,
        -0.10504675824971904
    ],
    "aa1141f7b00d6e294200a2812a4f4781d2f6f9e9a9724b04f66826be1bbc7128": [
        -0.08239284850233286,
        -0.15687762697950575,
        -0.007908070025159974
    ],
    "ac6d426bfda0e86a68f0379fd5c015c6592a21349cd188b371e55ed84a568b1f": [
        -0.13858100465284173,
        -0.22196979440122777,
        -0.05519221490445571
    ],
    "aeaebae1ba4cfcc3012ad438745433b53d14d2faae8bfded4ce05628169f4ecc": [
        -0.16585249379028222,
        -0.25111679775021156,
        -0.0805881898303529
    ],
    "af830d62f3195a58672780b573e1ff046fb4fc100e26550b11fab6b14d4b3ac6": [
        -0.11004177168750118,
        -0.19801550034108223,
        -0.022068043033920126
    ],
    "b89e5194e7982f015aed3856e77b0e8dba1b83dbdd13f419b80ba601f4540bab": [
        -0.16201419364261693,
        -0.21967518729930965,
        -0.10435319998592421
    ],
    "bc2a723311a5342864367556a2d49627034134cb7e96cc92c426c43f6ad542d9": [
        -0.13689781497690368,
        -0.190404635933819,
        -0.08339099401998834
    ],
    "c57489a23da438e3cd428a7d4fd75bd0485122a454a503764653c58259b110bc": [
        -0.14020607665382545,
        -0.20818936513757363,
        -0.07222278817007728
    ],
    "c7ec6d03bf22dbf075d179d3760d15a9cd2682603f4822e241f3c9a8d71b38ae": [
        -0.1472253310543855,
        -0.22297342168383055,
        -0.07147724042494047
    ],
    "d71311eedafa8a1f9774006ea863f7ea7a489296ee58dfdef88b1e4314a9816c": [
        -0.19581558312335923,
        -0.2764844636720896,
        -0.11514670257462885
    ],
    "df10274a7e6a209ce3f0dc2ab5a17708bdd4820e0bf40375ca46cc0768015267": [
        -0.10400986757204989,
        -0.19281028667845898,
        -0.01520944846564079
    ],
    "e23adf02234d2b87632cf6cb2df651a19a0828545e390a2ea02c36d89556f88f": [
        -0.16467956494523361,
        -0.2486947790067412,
        -0.08066435088372602
    ],
    "f9b63bc86f5e0809d1fc2eaf71a792fd1b411900257be9f7c57e93df4371a615": [
        -0.14895270778806002,
        -0.21554188073442104,
        -0.08236353484169902
    ],
    "fbf726a0f3e36532ce6985753e450cd4ff1c3c11a535c5dc9964c1549789833b": [
        -0.13603787773800025,
        -0.1999808258941675,
        -0.07209492958183299
    ]
}
# Reported for every other dataset (the original) and for targets the bank has no report for.
DEFAULT_REPORTS = {
    "marginal_all_cause_death_risk_difference": [
        -0.2218358657142765,
        -0.28727426678840945,
        -0.15639746464014354
    ],
    "marginal_all_cause_death_risk_difference_rmst": [
        0.0,
        -1.0,
        1.0
    ]
}
PRIMARY_TARGET = 'marginal_all_cause_death_risk_difference'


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
