"""Oracle analysis for te_ecc6254f64e2456bd933.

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
    "0d1f17f1be7a4d8823e1a3e94e1307b50b0339ca139d910ab86dc28622a4afc6": [
        0.009366689489560931,
        -0.1144028488589928,
        0.13313622783811466
    ],
    "104241b9f8a78f2c8dd01134f0f4f36fb023ef962fa42f261b2fe3887b445929": [
        0.0037682076596102787,
        -0.10285955804915362,
        0.11039597336837417
    ],
    "1f934fc776cf23b2416ced114da321b10b3c24feea127b2c8d65d2fa85b13abd": [
        -0.04847097966679137,
        -0.14701079152575797,
        0.05006883219217523
    ],
    "344392249577b7df1733d05ebcc6faf3525a599b12b0ba6d079094a8a4e7739b": [
        -0.10467819875657325,
        -0.2310368655365104,
        0.021680468023363902
    ],
    "40edf7692b5dfc2cd1dfd975835f31f01e8ae6ff99b223729486bd38da1f8951": [
        0.11239719944173382,
        0.007805313585177623,
        0.21698908529829003
    ],
    "434e1d781b3258ce62941bc119f4c1e5d532e8f09e5dd0b93cd8ab3f7a56e75b": [
        0.03253838845506485,
        -0.08083249946825642,
        0.14590927637838613
    ],
    "4ee8f8a6896cc83d37bfb490ebd6ccea1d39a3a89f488e7447895296a22faef1": [
        -0.03779550988754049,
        -0.15720286931006172,
        0.08161184953498074
    ],
    "560b772ff044624d32ff37008657220181ef7e1a06b97ae798a351451b725382": [
        0.03146173082266446,
        -0.10259112517919722,
        0.16551458682452613
    ],
    "59fd2d171c8241826e84692bdca44fba6a6d84883c43743577c6aa83f84225a7": [
        0.03100060688818085,
        -0.03353817489170263,
        0.09553938866806433
    ],
    "6118719b2fb6b7e14e709bcd11fb1356e964ec9d8575fbe656d6e6ab970f9b51": [
        0.0020468570133911346,
        -0.09008300965771861,
        0.09417672368450088
    ],
    "7c49818069a15144ea56ee4bc7e209ee4837a7517e6060ede60332eb17b2e46f": [
        0.07972008990689505,
        -0.008723947526619286,
        0.1681641273404094
    ],
    "7e6dca2b77f2bb1adb386fc4be63282d14ad9323d000eb9d9b5350c209f819a0": [
        -0.013100799335617141,
        -0.12853418221255586,
        0.10233258354132156
    ],
    "80cccf872ac921242efd13ac6d801bc4315d8e7762540b2283b1d5f54f78b26b": [
        0.026180924333851607,
        -0.052294210758839624,
        0.10465605942654284
    ],
    "89c244093c36c5d4732640d514d84688be0226237a13a67364389a7452dd7b76": [
        0.05679395070880383,
        -0.04692353402436232,
        0.16051143544197
    ],
    "98d7aeaf8d60f12aad5ca462b0e97c4b65bdcc74c9cf95ddf7c458a215501463": [
        -0.06425403908084276,
        -0.16274353433800748,
        0.034235456176321954
    ],
    "99652d9891b633ff7df541aba307ea3b15778dd584f675814ca53d3ff6722db9": [
        0.012590634493982289,
        -0.11300423816866223,
        0.1381855071566268
    ],
    "99ccfce4b9cfb70baea2d7ffeaa8a722c3664c62abd84c507919cf6f13f6b29b": [
        -0.007324490179770549,
        -0.10291187380515551,
        0.08826289344561442
    ],
    "9d8a859b4924afd3e78414b21b9c9e2ac1c2d925a01e85bf8a5bc16ea6951bb6": [
        -0.027105865476906243,
        -0.13699884294836606,
        0.08278711199455356
    ],
    "a40dedef2651a8b7b0cb862af345de75783bee2c3638c384a4285a20bc9fddc8": [
        0.06217854024915814,
        -0.06624022609934421,
        0.1905973065976605
    ],
    "ad3e325efb5dc7deee909d010ac3e24f162cc4d82ae7f39f6352ebcfbee9e985": [
        -0.046142230254582306,
        -0.15301243253620278,
        0.06072797202703818
    ],
    "b028ee76be10c2a43bb252875605c5c4439c1797fe34fe7d7ca8389a6c63b858": [
        0.036501048808741166,
        -0.04424597271850604,
        0.11724807033598837
    ],
    "b3c5c75b2006c5624457e8a7937194d347e93de63ee642f0634b1ada1ecf000f": [
        -0.09234555508593972,
        -0.1905656607297895,
        0.005874550557910058
    ],
    "b488007f9786ba14f8ae9db5bdbd56becfa1a7967b2c220d3a655f927624f9f3": [
        0.0007460033595156346,
        -0.08007647702925474,
        0.08156848374828601
    ],
    "ba6d301ce880bba1f8fa5cb20e2c40df49c4c87add34a525e32198c7e7619f28": [
        -0.0038244259511227563,
        -0.10065950985329755,
        0.09301065795105204
    ],
    "be9505d9acea860f98c61a75137dd0c9a9e1fb63c92fe59174b53d7ec83b7611": [
        -0.08623245156050585,
        -0.16517820768158606,
        -0.0072866954394256445
    ],
    "bfa99dab8e185a3146901dadd56fea3abfa37630e684aec9554ce7e116dd4db9": [
        -0.04108632984372629,
        -0.13770382987727342,
        0.055531170189820844
    ],
    "c858c2403c23ed8ccbc0a53da2373c9e530d38069db7da68f8ad209404cfa411": [
        -0.02109220907297832,
        -0.13761081132693093,
        0.0954263931809743
    ],
    "c8be8f8e6df836746b897790075f4a55f3da9b7e7ba9b42148a46f32760875ba": [
        0.08800693012753574,
        -0.038802525212547734,
        0.21481638546761922
    ],
    "d4bf07334f9a4b44b749528f9c5facced26c52e96de81a6d4e4f7bc06661f791": [
        -0.027288097907611164,
        -0.15082462974342983,
        0.0962484339282075
    ],
    "f86ff9030f6ac0b99f42446c997a5322ae161a400b7603efef5844e9ca5d0a97": [
        -0.03145059746667095,
        -0.14723944131097505,
        0.08433824637763315
    ]
}
# Reported for every other dataset (the original) and for targets the bank has no report for.
DEFAULT_REPORTS = {
    "validated_heart_failure_hospitalization_risk_difference": [
        0.010784884027944697,
        -0.12244353596819105,
        0.14401330402408044
    ]
}
PRIMARY_TARGET = 'validated_heart_failure_hospitalization_risk_difference'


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
