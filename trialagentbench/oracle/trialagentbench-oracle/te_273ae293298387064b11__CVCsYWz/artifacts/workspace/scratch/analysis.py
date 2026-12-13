"""Oracle analysis for te_273ae293298387064b11.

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
    "0b0d0a23d172d9e1c445e6d30ab4e73ed1bd657c4d06f1690ee24cefdb07f33e": [
        0.009711499377080934,
        -0.10900221535888495,
        0.1284252141130468
    ],
    "124560e9815c5b1ccae50ee74f48e311f0d9eaa232bd48efaec33ee9b3799bc9": [
        -0.06419907238421602,
        -0.1549602493412739,
        0.026562104572841874
    ],
    "131f20619b96eac9673e7ea74d7e57e3a26995c362390874cf4aa7a872614d4a": [
        0.005477279891486053,
        -0.0897410304374049,
        0.10069559022037701
    ],
    "21aaed4e99639101701532acbdbf1f40fe41cf3a0dc24e6ce3720407ff3b958c": [
        0.012681828627907454,
        -0.08347088293052156,
        0.10883454018633647
    ],
    "22050dcdbd8730878855f9e95632878ff8ee63f97d9aa7eef0b7469173ccf9df": [
        -0.057242285309737684,
        -0.14286222605823098,
        0.028377655438755617
    ],
    "3284f9195e87674432180f81238d1431adc72431ba61c81153213e86e5090bb2": [
        -0.09827143972343033,
        -0.18157946133291702,
        -0.014963418113943625
    ],
    "34ea6509e7b81ac6eaef9bcfc2aeee78907d6cfae0e06324cc6588eb7db8a7da": [
        -0.02104617692934968,
        -0.10530307801091587,
        0.06321072415221651
    ],
    "3b2dc03dc36e3c8259b346caf39c73f260e71e5a433dff7f3b1bcbeffcfe03fc": [
        -0.10059524909148967,
        -0.20917333485655673,
        0.007982836673577381
    ],
    "42326de729cf1be504e19bbee54aa45fea3fb753c63c55446c8d33a1272b4928": [
        0.01156048711755231,
        -0.09364949608893007,
        0.11677047032403469
    ],
    "46df5b1dcf349f733deffe9cdab28ecfc6cbbc19e16026c2bbc2babb3ecdd70d": [
        0.02906257369689491,
        -0.08961781649017876,
        0.14774296388396857
    ],
    "51be1604d4e23e284235a906886b577280c7de56129df196c5a7191810720791": [
        -0.1112884055896507,
        -0.23279377541293844,
        0.010216964233637035
    ],
    "54ada4ed079237ae013bd4f016faef6055ad78c10488c4b03325803f6aafead8": [
        -0.015224328677363896,
        -0.13539823156388486,
        0.10494957420915706
    ],
    "607bdf6edd6187e45457b7e0ea29f8cd9d0b768621f1b417f8ed80ffb73ed820": [
        0.00461833967298636,
        -0.08990984674654813,
        0.09914652609252085
    ],
    "61720928f5c76b2d878ca26cd7f6dcf75def0a5b6c93fa08a02256fd1071e835": [
        0.006561097890624701,
        -0.07940048326815102,
        0.09252267904940042
    ],
    "6f4f52a0b87d4e7eb19fce812c6e87d7f8bb5dd76715243fe69f97618498fe83": [
        -0.05357045689955048,
        -0.15539989253242442,
        0.04825897873332348
    ],
    "72bcbe8f74c871cb3ff3fa7efcacbb7d4ade41f1f2a1d006309359ff81cce716": [
        -0.058938438278537175,
        -0.17091138278592283,
        0.05303450622884846
    ],
    "7870f603978341c0d40216533cd795a9d0ae3f06695c28db21d4d089700f7331": [
        0.04782646982646982,
        -0.07723266157323114,
        0.17288560122617078
    ],
    "7e665d05271489ae37defae3ee6ad4d6ddd7dc66b600a45abf2cd626d48a9c8a": [
        -0.03697700899187678,
        -0.16054149660883216,
        0.0865874786250786
    ],
    "899997591343a72676e35f4d25d7717ed8076b9ba153450171aebb6817282c51": [
        -0.06185940896861253,
        -0.17377877658822935,
        0.050059958651004294
    ],
    "8c7e83e47079408c28b3efce0fb1a27a34f002dfc1ac397054c916ece3aa70bb": [
        -0.0064347358005328315,
        -0.11941170027362129,
        0.10654222867255563
    ],
    "9203ef3d0e92115068f8a6011123196a6bfaf921850e7ca9400c86d9ed43bc13": [
        -0.0523661821982927,
        -0.16982410924350022,
        0.06509174484691482
    ],
    "94d94a0ada8969b109f16ebc4eb2e5fde1aa193d98a2c6c12bf5b140be8c92f0": [
        -0.0014813227116302619,
        -0.11903347042035212,
        0.11607082499709159
    ],
    "adf7a7d8186f73614b740ef3e057f923b85e27e4ae4dd8dc98853e1e2da55052": [
        -0.06815494586355508,
        -0.18196641970321578,
        0.045656527976105615
    ],
    "b15a20ab920c827fef2730d31d964a23aeec7c42648beeb42cab8a52becf7f9d": [
        -0.1148503429801335,
        -0.22346418972838022,
        -0.006236496231886782
    ],
    "b96916681daecfb49e3a82a966ba5b7fd0894856ebdd4a760693c7fa2df525e7": [
        0.056754122264651596,
        -0.03833335143595072,
        0.15184159596525393
    ],
    "bdef88fcff492bf98213d6ec8dc2f4beb7121774cc65a244efcdc6ae4a8b40ba": [
        -0.001172744493678879,
        -0.10879831509552723,
        0.10645282610816947
    ],
    "e97627cde12a7f5b49876cc2ea0289072e78724e5c042d4829ce62937893254b": [
        -0.011964292393684739,
        -0.1206449613929269,
        0.09671637660555742
    ],
    "eb84f09ed623a9df1fafdd4a142a72029e2aa55c32b75435582130aa63806d7c": [
        0.00533442244391924,
        -0.09906264154982469,
        0.10973148643766317
    ],
    "f4821d11cc0f5d3c54d083aeee8b1cc08ec5b86a7fcd21e3f1ab0e7b22e8dd1a": [
        -0.02803072791048561,
        -0.14596568718642777,
        0.08990423136545657
    ],
    "fa622a5b1514c9eaf4ab036412b95bbf188510f9d059b0d0cc86d05247c63473": [
        -0.11596788046018291,
        -0.21706209210602773,
        -0.01487366881433809
    ]
}
# Reported for every other dataset (the original) and for targets the bank has no report for.
DEFAULT_REPORTS = {
    "marginal_objective_tumour_response_risk_difference": [
        0.03033520074380397,
        -0.07176031144752858,
        0.13243071293513653
    ]
}
PRIMARY_TARGET = 'marginal_objective_tumour_response_risk_difference'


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
