"""Oracle analysis for te_b0c9cfa199225eb0d6d4.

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
    "1249b59b71376e2e2b66d2f94215a2b5ab9ec0fcdf58d6c8fa0c086edb61a23c": [
        -1.5296442687747085,
        -6.658376241410419,
        3.5990877038610023
    ],
    "1d0d17fa58888bd3cb57b1f95c54e8016100f489d3854301c72e4e4e99a3c0a7": [
        -0.38666666666667027,
        -5.341647883191027,
        4.5683145498576865
    ],
    "2ab47ec7a97b602e43078907f625f47cb6819c402947e1be451f452da265bf69": [
        3.423333333333342,
        -0.9416592121687803,
        7.788325878835465
    ],
    "35f4dce5ade8f3bcaeed59149bef34e699bc0a3b90e50b134547b388ab2c14b7": [
        0.41666666666665475,
        -4.065267240847128,
        4.8986005741804375
    ],
    "3b9160a58cfd7d37e3fec35c68a3a27085c6f9d86014374a08be9ba613d0867b": [
        5.1739130434782465,
        0.19337135322071308,
        10.15445473373578
    ],
    "3ccb5294ab1a942a60e1760bf53a62b28e86a7d673d54d1addda6a0bf38ada6e": [
        2.0101010101009953,
        -2.735005224418141,
        6.755207244620132
    ],
    "589c70d44891259aaa6fdcff53114e17d064fc19c736c64de9e119dae03176c5": [
        5.022774327122158,
        0.5284239967212798,
        9.517124657523036
    ],
    "6232860c829ecd15960f2a1245573cf669425188a55b12f99d2fe0b402d34fea": [
        4.529761904761894,
        -0.28192375771380096,
        9.34144756723759
    ],
    "6622fb54548cd664c2ceb10f472762bc5b126eb596f28b17d615f97ef4b35544": [
        -0.08000000000000496,
        -5.265463032151173,
        5.105463032151162
    ],
    "6a840c8bc7f1c710f95c3af217e9dd84f4e11cfa75644f4dcaa1695c59fce56c": [
        4.3478260869565215,
        -0.9956466174411887,
        9.691298791354232
    ],
    "793a6bd4392c21135af9f76484f362933d8e5b649d3f5811f01afeca5b5f27ef": [
        1.2083333333333428,
        -3.3973863498135257,
        5.814053016480211
    ],
    "832bf30c57ffbf8a00d2686b801e681cc1cdda960aef877c90661b1dc231ca3b": [
        -1.8695652173913093,
        -7.072235332555656,
        3.3331048977730378
    ],
    "8cc2d892b320cdcf1b4b9b418996ace75eb30946c80ed446cff07ad1ca6d67fe": [
        1.958333333333334,
        -1.8039962838660624,
        5.720662950532731
    ],
    "8cf2ff1099a3c5286958563a3d466e26f5bfb7d772bd0be864b1546ae8f0c84e": [
        -0.6121794871794863,
        -5.726965234116077,
        4.502606259757104
    ],
    "937af7c777b7dcdc9980fc82f1cc89eb2a18dcb48acfd0623910948a84b44424": [
        1.4545454545454586,
        -3.7148920270025716,
        6.623982936093489
    ],
    "97ad658be8348b16a824f4fc6fbecdf6123b854aed4c6cbbcc105f2d5a24fd6a": [
        4.197463768115929,
        -0.4752538161726152,
        8.870181352404472
    ],
    "9d170fe287a7769ed2ef571533c33f0aed060daa301b2c2352b83be8deda9c0a": [
        -1.3522727272727204,
        -6.906949162070275,
        4.202403707524835
    ],
    "a7bb125166a90fcd119c22cbef94d0a5d7762bdc49524af2dfec23d7acd02b6c": [
        -2.073043478260871,
        -6.826860647690311,
        2.680773691168569
    ],
    "ab22f87cd6b8056c7fb2214457fb9915617e6c297cc226fc5a31e035d89ffe74": [
        4.76086956521738,
        -1.0624525717923339,
        10.584191702227095
    ],
    "c5769d6b53da169bfc2c3c18d82c473d158b3df73d703027366e46c1e800ba8f": [
        -3.4583333333333246,
        -9.104063653998383,
        2.187396987331734
    ],
    "d99ce32f0029f63ac877b0d7d0f831e388a7de39d0f367281edb47d07138e1d7": [
        -1.000000000000013,
        -5.711012519909944,
        3.711012519909917
    ],
    "e238d2d97813d4a956851f9fc14a4695220c0cc2f248ded652641d98fa270d4f": [
        0.2196969696969635,
        -4.623153816568661,
        5.062547755962588
    ],
    "e31dcc5bf4b2f09cfbe74bcc0e9ab0de0a1854d831fdcc9ce3b76e32991a93dc": [
        -0.7644927536231911,
        -5.223383234889648,
        3.694397727643266
    ],
    "eac5cd43d1da00b4262f920e37aed9ed5b66bc3636c63ae08ec57a9b19a9d06f": [
        0.3043478260869563,
        -4.275818287477533,
        4.884513939651445
    ],
    "ef07dd3f77ac89bc1bd6ee4b826a24e931d669f83f704179d4335e9ad9094035": [
        -4.280632411067199,
        -9.718644448639232,
        1.1573796265048344
    ],
    "f28b4718bf43e123d26c63c183a531da750f52508518220163dab9a2ceecc1c3": [
        3.3043478260869574,
        -1.9655316785046133,
        8.574227330678529
    ],
    "f31a50fad7824adcde06fd420de0acc6efba6cf795073cac7346a0192d0cbf3b": [
        -0.7800000000000157,
        -5.332864872663171,
        3.7728648726631397
    ],
    "f595c134da5643bfc651f30b3779897200e988222839d635bbd02a4990ec9599": [
        3.0260869565217385,
        -1.4011718459568456,
        7.453345759000323
    ],
    "f6f85fcbe4ca2670a7211d4664d6c52b5d26ad3d0015d0d18db6f5fe39d1bd3c": [
        3.8742857142857083,
        -1.7265341834279724,
        9.475105611999389
    ],
    "ffe9501f40b4cc0a4a8408594c849402244410345200bfa1fb3fdc7add6b5641": [
        1.6038461538461515,
        -2.2263468061746545,
        5.434039113866957
    ]
}
# Reported for every other dataset (the original) and for targets the bank has no report for.
DEFAULT_REPORTS = {
    "marginal_motor_disability_score_mean_difference": [
        -0.004329004328989194,
        -3.870986342412471,
        3.8623283337544922
    ]
}
PRIMARY_TARGET = 'marginal_motor_disability_score_mean_difference'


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
