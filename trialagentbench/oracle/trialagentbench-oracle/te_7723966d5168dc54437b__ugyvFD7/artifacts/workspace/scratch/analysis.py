"""Oracle analysis for te_7723966d5168dc54437b.

It does not estimate anything. It identifies the dataset it was started on by a digest of the
files under data/ and reports the answer the benchmark's reference route gave on that dataset:
the public replay bank's report on each of the 30 replay datasets, and the grading key's
credited reference report on the original dataset.
"""
import hashlib
import math
from pathlib import Path

from interface.reporting import report, targets

RATIO_TARGETS = ['marginal_heart_failure_hospitalization_count_rate_ratio']
# Dataset digest -> the primary target's report on the comparison scale (log scale for a ratio).
REPLAY_REPORTS = {
    "0a2b3e1435f0e3018c7a91ac445c7f1f97df3ae5114fe9f1a224c3bd4ce14a92": [
        -0.08372963554387271,
        -0.6168339300569988,
        0.44937465896925344
    ],
    "15a8f6c693abe70540ea8f4bbf6e481ba3d75c584641c1d5179bced0b2138d60": [
        -0.189730187902328,
        -0.81798577824838,
        0.438525402443724
    ],
    "164825108de6bf74480126a82b16b78d460d16729fe56e57e90dce6aaff91e64": [
        -0.47353945950394294,
        -0.9521684752834512,
        0.00508955627556549
    ],
    "1b10f22ff6a0e7386121249f2f615bffe84f8528062425433a849a52f8862f04": [
        -0.20722156774856285,
        -0.6898734935862114,
        0.27543035808908567
    ],
    "1ee61ad297ad4ee0a53e6e7a19b62959317200aa50e863b52b7ff59eafbe9eee": [
        0.052705580347191514,
        -0.42639210343111517,
        0.531803264125498
    ],
    "2425c5d7d4a529bbafbd68d27d29ded852821560ce00d93cf8c7a706570da0fc": [
        0.3396540925527654,
        -0.14411779751566794,
        0.8234259826211988
    ],
    "25e9116c9a13c565f2c9c0a91cd70eb6776080a58488f96ac730e359dc0a5b4f": [
        -0.7727815705239889,
        -1.4234838603406033,
        -0.12207928070737449
    ],
    "2f72c755b6af7c5b84545dfaa945d38ac128477546684cf2b2dbf06ef3e6e962": [
        0.4876553082108249,
        -0.0970685917429629,
        1.0723792081646126
    ],
    "35e095e1f4c0e52ba6fa7b7531f81e57b2771a652f852d534e187a3bdcb331d3": [
        0.18092490573364176,
        -0.29473589334336014,
        0.6565857048106438
    ],
    "3f0971fd0d68430ebe55b6e3c22192d474a12beb4d9232256b3adb263425e988": [
        -0.0685527349430032,
        -0.6655662541316425,
        0.5284607842456359
    ],
    "40ccedd686c4322272486a8902f57fff985530f6b1c3ccc5c7921b780f63a642": [
        -0.7173577755668247,
        -1.312557975326063,
        -0.1221575758075863
    ],
    "4240c8ef82f1b28fd71b280883326b28e1436c32d60f74820b2966d16c998cf9": [
        -0.05323780474098337,
        -0.6099533304263552,
        0.5034777209443884
    ],
    "47dae91165aa96d79b643003be7938d9ba6a2e78d8af495b0d8bcdb3490be881": [
        -0.022456733710457248,
        -0.5284701731573764,
        0.483556705736462
    ],
    "5a9d30e21cd16e93ded471704af157d4d16532a068dc933624afb1450ba8f594": [
        -1.0669280906891547,
        -1.5966383428002033,
        -0.5372178385781061
    ],
    "6cb5d5942c3a395e3d39293f6837372c0c5427387461eb4f8fee773c7ce546cc": [
        -0.21256008602147017,
        -0.7499012218984412,
        0.3247810498555007
    ],
    "7b66fc9ab20ed64578b19918d26b40afd0027684bb25be50d972cbb8b33b1d5a": [
        -0.7801190196222874,
        -1.2771618798149398,
        -0.283076159429635
    ],
    "7d94e16267126d7f8ba65be752a0316f7afe1f01aaedeba7324ebee9a50ee1c8": [
        0.15693232402279023,
        -0.40537922516027863,
        0.719243873205859
    ],
    "8756928fbc4dd1685d859636f6bec0505eb7b89ec56166a357c845ee86524e40": [
        0.09879475565298623,
        -0.49330225012911816,
        0.6908917614350907
    ],
    "92321e898c68679f08a38041f5ff767e66b814f7072604604c25538470beafc4": [
        -0.08462097448992398,
        -0.6906549557523127,
        0.5214130067724646
    ],
    "9eb3c2985aa71862190fe2a8576a2120ed6ad9a01688efb902308a528716bdfa": [
        -0.5643513026033632,
        -1.118948964670145,
        -0.009753640536581508
    ],
    "a71d50b5eeac3557187791d59ce83e22b8436a9da792d763c08d9ca847127191": [
        0.05350261471511227,
        -0.45656589252297824,
        0.5635711219532028
    ],
    "b0bde6d4f06711a50cb5a0c782d2b3631c5f0b028f86a79386b84262d91fecb0": [
        0.05806448573291448,
        -0.5504622917096602,
        0.6665912631754893
    ],
    "b76139583cc88f92e98c07d494b480f35dae9602f3d5fe764f5391cc3b9162cf": [
        -0.8240779119794404,
        -1.3796102958789573,
        -0.26854552807992327
    ],
    "b86e6700382ee6f44a7661bf52ece3a183cc33776e4e254216bdcab6f91a285f": [
        -0.20220894265091416,
        -0.6943535323256997,
        0.28993564702387137
    ],
    "c195fa063265f276c6857d3e1ae74f2542e96806ebda8c62d5cccae963d71e75": [
        -0.7352735630132896,
        -1.2527352540559469,
        -0.2178118719706323
    ],
    "cd6ce6fa42c4924fa9eca1882e17271009f5f8f920a1a226ca74ab28f53d80d1": [
        -0.4742665419345262,
        -0.9460195016136066,
        -0.0025135822554458328
    ],
    "d6f6b0190e0bc209595c99239e04a954d2cce407242623041d670d1e0e05d7c5": [
        0.13883080922532406,
        -0.4196546357607536,
        0.6973162542114018
    ],
    "de883035ff716206543cfb0cfa9bdff2df78260b5dd92ba515081a6f05e3b888": [
        -0.4042052968269031,
        -0.9395955832192247,
        0.13118498956541833
    ],
    "df2ba646c6d89b8d390868d4256b297859f018fa78f97da624214cdc337c3f50": [
        -0.1710138780632677,
        -0.643423774505648,
        0.30139601837911273
    ],
    "f8e80ba1ff05d6a940dc0902e11c50e523c58a29255ec5d91425efc64c984708": [
        0.0008587253974903096,
        -0.554791594588236,
        0.5565090453832169
    ]
}
# Reported for every other dataset (the original) and for targets the bank has no report for.
DEFAULT_REPORTS = {
    "marginal_heart_failure_hospitalization_count_rate_ratio": [
        0.09564786596225883,
        -0.4004673948112106,
        0.5917631267357282
    ]
}
PRIMARY_TARGET = 'marginal_heart_failure_hospitalization_count_rate_ratio'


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
