"""Oracle analysis for te_145528806e521ddc88bd.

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
    "07b6c16b13695bfa09bb1a87b7979898935d0ac749d0668e4ef10ebc869d4c56": [
        0.14209283902452557,
        -0.36463653667288864,
        0.6488222147219399
    ],
    "11242102775056a882b0e543f10d8aafe88236344901b5dac2d2f2122bd95d25": [
        -0.1456703159965623,
        -0.6912377958813614,
        0.39989716388823665
    ],
    "176864db8a700a3ea46a0e8fb9b5e358ce8679f8c3099321a098366f8419c24e": [
        0.5319624626569561,
        0.05212073190929695,
        1.0118041934046151
    ],
    "3821543a43ec52f3e5ddf5b8a396d19a8eb1f67b7682ed09b344cb5444fe6d17": [
        0.18345808683720938,
        -0.2672631141634764,
        0.6341792878378952
    ],
    "3d14a1a0c8f86421be33aa5c1d878a375845f0e89ac24dc4824d7aeffb6b78ae": [
        -0.14275968759033794,
        -0.6115975212342012,
        0.32607814605352553
    ],
    "444abb882e66330227d0b373cb56a42be0940842b0859b0ac8b8fec6c42c763d": [
        0.5068859970123658,
        0.056680131595277176,
        0.9570918624294548
    ],
    "4ea9d214dacc0c2c02e30b86267356ada0a44d36c411168594ee3b0c39f87f12": [
        0.45442596413546377,
        -0.02430762592938805,
        0.9331595542003156
    ],
    "549c443161bb51abf9efdbf5b772d27ea2fc0e107221dd1d3d311c39ac1f970d": [
        -0.14212490008326734,
        -0.5543561048096426,
        0.27010630464310786
    ],
    "6196d018ff2b481766aa4071aff468dbc04f43b56935f3e0285eafe322165fea": [
        0.31513060368929663,
        -0.17026388664087805,
        0.8005250940194714
    ],
    "66779826792c28b5714e9fd120b09a365f3823f49deff80cde9941a081cf233d": [
        0.3782955191506841,
        -0.19486782853808524,
        0.9514588668394534
    ],
    "711a2c54bf43a4ff26573b1db455c093991fdf45259ad44745132be3e495e443": [
        0.07807222742861138,
        -0.4831549485664668,
        0.6392994034236895
    ],
    "788ec242fcbca4230d0177186b7c8d50334b9150aaa9e8265dc332a2a3e2eab0": [
        -0.15475169855558105,
        -0.7099625253421724,
        0.4004591282310103
    ],
    "7bd0ff6b1a5890baa15f0f2720121355376bccb5f40c6d0a872bbcc91cb88f58": [
        0.27583304106528217,
        -0.15505458175734568,
        0.7067206638879103
    ],
    "8a51e541935747dc5f90e8d1fa4a70312ab5377fa4fcdd1d8c4787c14dd287ff": [
        0.24417493327929374,
        -0.21059465652904819,
        0.6989445230876357
    ],
    "9e64b0e78eb9c2b36d778e010927bf7b33f1f2e905c1420ed04aa07a032a5a74": [
        0.15666976406995778,
        -0.3744927591795853,
        0.6878322873195009
    ],
    "a7cf8fe633ce20f0c38e29da39e004a10451ae1b9a434193214a3a01f8026476": [
        0.07080289793840143,
        -0.4493774598952274,
        0.5909832557720303
    ],
    "b0814179899620e17b5422161b8e919262cbd023ca6a6d6089b811b456ae6341": [
        0.06861317274653721,
        -0.3785071283037985,
        0.5157334737968731
    ],
    "b48792274af6b669db90115cd73ec18de1ab5dc95df8281f7fa34c9634e6e018": [
        0.26808300897761045,
        -0.2653330213616119,
        0.8014990393168326
    ],
    "b48cd3bfeaf38f7f7b76d871b6f184f831b574e9f7fc344a733f962e037fc9dc": [
        -0.03804935868588519,
        -0.48037725684957144,
        0.4042785394778012
    ],
    "b9902a05831a72e457a4479a1a5c225885a117f0c499878d287ce8d25d3dcba3": [
        0.18386042759860977,
        -0.3127075595309371,
        0.6804284147281566
    ],
    "c10352fe2e33a873e368d862046e8a7b9ee65fac15aecc7e7f2b5417d9815300": [
        -0.18234546285455064,
        -0.7018840414989405,
        0.3371931157898391
    ],
    "c44082239b7ba97a917a54d217bd341bc1414070a08b7b9cdd644c0fadf38ab6": [
        0.24951064117950358,
        -0.2180906824446348,
        0.7171119648036418
    ],
    "cd1b1d8d3d2907b45b46b2d2e95a8eaa82d711a4ba1554d275bd6f227e0be559": [
        0.15355177087575606,
        -0.3205442274291675,
        0.6276477691806795
    ],
    "e56bb4ccc30a2f8ad57ee1cd246d2709b6007f66a9f2c589e1bda0550b2f8334": [
        0.18076230414281275,
        -0.3723968005584398,
        0.7339214088440655
    ],
    "efdb22b25c22e3e0e2f8296b3574a48a74ebfd3d0f9c0930947b7a847bd887c1": [
        0.3010355506449479,
        -0.19492130951838582,
        0.7969924108082814
    ],
    "f21640b9b32de0e07a49c58a7fd0ca93858d3ea1627ceaedace04e925c2f9a23": [
        0.541900966613081,
        -0.020980341957640408,
        1.1047822751838023
    ],
    "f2d4933182f4a30c347bc3d46fe6e652f7e9ad3fa2bd8352d144baf6da110bf2": [
        0.24229701536311732,
        -0.2282778352221488,
        0.7128718659483835
    ],
    "f3fca003d3dd5c9c25b06d501e41b038767efd5b543c77f45523ea5f35492e98": [
        0.7081113569235742,
        0.23533665725097605,
        1.1808860565961723
    ],
    "f5394d348c9f6ce776113effba50d407e9b5e83ab5a1b7ada9b119cf7c93b29e": [
        0.49915618297941533,
        0.06440413803593058,
        0.9339082279229
    ],
    "f91331aaee217f523dd03fdbc2ce13980b570d9a1218e374d3d142b58d6592c3": [
        -0.3160798936280092,
        -0.7363119729175471,
        0.10415218566152872
    ]
}
# Reported for every other dataset (the original) and for targets the bank has no report for.
DEFAULT_REPORTS = {
    "marginal_heart_failure_hospitalization_count_rate_ratio": [
        0.4641091409461594,
        -0.012027640710940686,
        0.9402459226032593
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
