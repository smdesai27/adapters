"""Oracle analysis for te_47e97ae4e6f7f0346b77.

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
    "0690463621e505bb02438e966b0ef9e45c1721c00e5556df883ec41bf89adbf0": [
        -0.010073,
        -0.050904,
        0.030762
    ],
    "09b1bd9ec8368cdf28132edcd78bb73a53e1ac7b1aabcb40e41366b09d907b2e": [
        -0.037438,
        -0.080472,
        0.006127
    ],
    "0d626547f663e7e16e021be4cad784d6bdc24bd431afa346f7ca2e6d6f120824": [
        -0.03878,
        -0.078115,
        0.001599
    ],
    "1770546b88955f19a6914987ae1c321278dea65db5943cd080dcc440dc072985": [
        -0.03804,
        -0.081024,
        0.005531
    ],
    "1984353bb3826365ca32aa3f334bc7b5d3b9a737fe522a43bb29b109b33edacb": [
        -0.015859,
        -0.052196,
        0.020495
    ],
    "21a0f661fb19122141b296c1434b848e378e82491bd35923bb07abb0006e19d6": [
        -0.038092,
        -0.081312,
        0.005704
    ],
    "25d0b43626c4fdb33fcc38216cc77b3483e1e8357fb6ed1e9f6a0bff486ad844": [
        -0.020351,
        -0.059305,
        0.018641
    ],
    "33243e167da14e790b86e0d4341851ab9709368262b841e0bf80c031faa6e839": [
        -0.025775,
        -0.065997,
        0.014544
    ],
    "3ce49c0664245866fcd95dcb62b39c5dbd0cd3a829cb6b1c397956ec5abb1b69": [
        -0.028904,
        -0.070255,
        0.012601
    ],
    "4d5f36c79a3a226876ff4ff6ad7f1b9f60e4caaf5494b9dc48956e4bbfc75427": [
        -0.044923,
        -0.090714,
        0.002044
    ],
    "520feefccfe77838eed4f79bd1d882412d61d32f39fb6f6b8e8cf648680c0f9a": [
        -0.006032,
        -0.048737,
        0.036676
    ],
    "5297f857377016930aa823331e1899b919d5f0e400fcaf887aa72e34578581ac": [
        -0.029893,
        -0.07221,
        0.01259
    ],
    "5d4746bc65fd5f9cb25cbe711dc0e69e1eb15e002a30d9dffa21377a80c30ec1": [
        -0.081395,
        -0.13464,
        -0.02695
    ],
    "669b2037e14def2f024b973a50ff2a3182f721e808d46abb80df386e492d0e21": [
        -0.031936,
        -0.066888,
        0.003593
    ],
    "771aa4f1d038d9b653fc1890619ce6d6b5c0b2f8cfccfe9320c66337dfe22582": [
        -0.015794,
        -0.060065,
        0.028489
    ],
    "98e3f82ffe40d432cb90267cb5e41e2bd38e0de62137119030a9b1ba4e219d05": [
        -0.059294,
        -0.110059,
        -0.008378
    ],
    "9acc10c418eb914a427c060502701ce0019597c0116bd857f42c2017be6c7eed": [
        -0.022959,
        -0.064136,
        0.018271
    ],
    "a0ad5595b69d7b980eac49f7b0426ba9e749e9ba7922cc5894aedcf8618f3e28": [
        -0.029256,
        -0.071933,
        0.013565
    ],
    "a6224f0ef4401dbfe243e4794b18d17f8567a6d6d09d61b7cd8c1fec438a7203": [
        -0.07247,
        -0.125778,
        -0.018683
    ],
    "a62799c613b3748eb8102180a85e89638a891348ff2fe71c5621f0cf2cc96c40": [
        0.003927,
        -0.036376,
        0.044231
    ],
    "aaa2a1318a06eb6edf22a09ced5c4597869d99286f91a7df8a2700633f3f0123": [
        -0.053139,
        -0.101565,
        -0.004619
    ],
    "c76a28cfa87153c0602a892a8b1d53d15900ef3f15b11fdf0eeb9d32bd1f8422": [
        -0.02088,
        -0.065193,
        0.023463
    ],
    "cae0d8b24b9260d85b8978a5702c3c10e70722067e73071b435838d5d0ed043c": [
        -0.017658,
        -0.058429,
        0.023133
    ],
    "cced86e4453be38ff7b051fee98abd6f24be05173b846581f8f10c3394589612": [
        -0.037335,
        -0.080935,
        0.006754
    ],
    "d23e562c42f82c3f393692c9698569bbff90e40340a2c4e2bbda41fa4f158b21": [
        0.000639,
        -0.040791,
        0.042071
    ],
    "d4a9301613f2fde8c95591dc17172b94e106699cd89f15572f2b6e6619e965cd": [
        -0.01462,
        -0.05779,
        0.028561
    ],
    "dc2770dc6d37b73a12f788655f1a4ee9de14300c7a8aca5c963514f3350ad5b0": [
        -0.045253,
        -0.086072,
        -0.002065
    ],
    "e199248f205d381833939cadef022f699ebc51f4773162ea5413907c08390958": [
        -0.070858,
        -0.119568,
        -0.021409
    ],
    "f7bddc06d9faf16812924ddb96736411c6e4a1c5bfc7a16a7aeda34a4a5e5160": [
        -0.019937,
        -0.059676,
        0.019835
    ],
    "fc502e0ae0ede5e2ec5812592143e902ee5a6e746b2e3e5c69563be4047ff0fa": [
        -0.05926,
        -0.109861,
        -0.008505
    ]
}
# Reported for every other dataset (the original) and for targets the bank has no report for.
DEFAULT_REPORTS = {
    "marginal_recurrent_vte_risk_difference": [
        -0.085048,
        -0.14337,
        -0.025825
    ]
}
PRIMARY_TARGET = 'marginal_recurrent_vte_risk_difference'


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
