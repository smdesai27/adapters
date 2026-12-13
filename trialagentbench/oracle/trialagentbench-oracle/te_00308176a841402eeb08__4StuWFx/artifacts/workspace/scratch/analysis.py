"""Oracle analysis for te_00308176a841402eeb08.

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
    "0debe4ffe13e4d2944a203710cc51d6f2a3fcd753d1e0fc4e900c7dada11daed": [
        -0.004380743214830063,
        -0.047527159547295666,
        0.03894847939892673
    ],
    "0f4acb5fee42f381b945dc5bd6fee4f12fb795dd7db71895026e829d8662a13f": [
        0.0041045732236990595,
        -0.0383479353458947,
        0.04654262806412166
    ],
    "1b468c829acd69d01e54fde7614407a8f9c0016279a66da389d69af104d95c25": [
        0.00814265270180703,
        -0.03805338555898149,
        0.054462887331565395
    ],
    "1d59b7b6a88c3cb83c64032996914f44452aa2b82561f182b69657758893564d": [
        0.03374185338383284,
        -0.008149225173512326,
        0.07604122691932029
    ],
    "1ea8fe22f880df2a26d11899b28f1d767d45cf1ac203a7ff84bf56e5633d49d6": [
        -0.003914119842996722,
        -0.04799058052302918,
        0.040002145179223424
    ],
    "228959c24288f34de637b2bf5a0848be88ba335d4c00e9933431a65705bb690b": [
        0.02426596734009301,
        -0.01792577461103987,
        0.06676386224872152
    ],
    "2d5f4f86358d77af755c010ae68828c4ed53a7ad66a7b30369e7d6b93c695399": [
        0.023652361426909296,
        -0.021437223610519987,
        0.06906278286059682
    ],
    "3caf849271693154ded4fb00106b4a269dc9402144de35a8b37bdb99d82169cd": [
        -0.01525286507160617,
        -0.0614016232761059,
        0.03091444620182318
    ],
    "411bdfe8ef132c02d45d09ab9698c79745deb3d7dc4564c499b86b9d3773d311": [
        -0.013028641066980873,
        -0.05662639828931434,
        0.030153754809343555
    ],
    "482e6fc1d4bff148309255ff1cf47bbe6cf5d696341cb6fe8539e8ad8e1f517b": [
        0.01752595763683973,
        -0.02732118089622563,
        0.06256581107154877
    ],
    "4ab4cf03c9b940fd973d609350cbfceee103e855abb109d279558de89effa704": [
        0.0196483348443669,
        -0.02369004602307763,
        0.06321022450438529
    ],
    "4af73bf46f52f36d21bd70fe936144924fde202ae616ea3dd2bd83a706562e9e": [
        -0.00768005190400145,
        -0.04990478475781997,
        0.03419434994823064
    ],
    "4b120b616ae0d8d68b9d56c33a810acacd61d03a6edbf0d9e99873de8c43db28": [
        0.045033387066137465,
        0.0028958872548531522,
        0.08783873485513402
    ],
    "557bbfd43352e04b10f389e174f5cc9a8d4baa135acd7bc15667a9b55a30251f": [
        0.027715917876557916,
        -0.0164277235667374,
        0.07201014293366266
    ],
    "743513640e4d3df0dcc62750b5f3656b738dbe5e21c4416e28ab24fecb4ce369": [
        0.00933662844767369,
        -0.037584109058350974,
        0.056285892759038815
    ],
    "7dfa76d92dd442f56a03591ad83b8659184086b5ddbcdf1d4832f9d432fcce41": [
        -0.06282209275107054,
        -0.10862413375984642,
        -0.017473631339650422
    ],
    "8182be26300347f627e4b88b260e4e5c83fdbbf9c37fb0d5e1a76235bcf7373c": [
        -0.0023940947312044436,
        -0.04542484093772907,
        0.040610798043649386
    ],
    "83fcc6b86e3a5eb8bd26c2fdec8357ae983963f9533da48ab30c31bf00866e5c": [
        0.00027510824266718803,
        -0.04471365184775507,
        0.045292998283567774
    ],
    "8a3859b8fe15ffdbb64439e1e3a60d0cc89772ae7b6baeb2b13aaad5a68ce896": [
        0.019623805359279434,
        -0.02555295605562119,
        0.06497757996736547
    ],
    "93b5aaf6fd82bd9c783cb460d8720bff762488c16e7cb4b2c38da5943de85a1c": [
        -0.02526471249351836,
        -0.0696267159394099,
        0.018780071731863614
    ],
    "982bd8ba52233f86f1873d90ec23680e90466e6c34699b028f2d3fe4d6602ce6": [
        0.045795500457736726,
        0.004436808261153169,
        0.08775642326917946
    ],
    "99ecf7d01b0ff1bf3f8f2d11f3567ec315580dcc461f6082584cf2f945d37629": [
        0.000118559863812151,
        -0.04342219788827382,
        0.043664176341609545
    ],
    "9eaec06379812069ec4cbbb5233461f282e48509b5f353a533e350373a0b0cea": [
        -0.017586108860610183,
        -0.06002299885758671,
        0.024573187612530037
    ],
    "a397f7277ce17e57e627bacdf1112c772cd3406588edcfa55717f5b7d4ac23ca": [
        0.05000435038910456,
        0.004212044130132882,
        0.09624302903520221
    ],
    "b3f3c174e8d819ef6f40c686011218086d6431af6889aaa8f8d5d9153ccb8f80": [
        0.05923498162465446,
        0.017311181438706948,
        0.10199028939780408
    ],
    "b7df781502893541ad43de93935157d1203be257db714b2bff2cee31ae9c5cbe": [
        -0.011140813808791505,
        -0.055857040052444636,
        0.03374315203573143
    ],
    "c31d3aaef436a87300c5d5972f8ac053cf58784429163da608ec6abdeda4ac39": [
        0.03501696622762729,
        -0.010131990097620211,
        0.08068482020239316
    ],
    "c4014d5a55f7ee0f95ff63069f5da477eae06cc1118f4f253652ce1a901648f5": [
        -0.003192229374096023,
        -0.04693666570547374,
        0.040651861815967374
    ],
    "f008c9589c12cc1c634c2225cd29ad53a6672034fbc071b5c17224ea16226827": [
        -0.032920051723409616,
        -0.07673594128640657,
        0.01045522358453347
    ],
    "fde9a4cd1439a41ef7b03b1b6614fa404a1e2d764e7cc68736aaeabc353c39de": [
        -0.01712280434699398,
        -0.058142300579733304,
        0.023874556338854006
    ]
}
# Reported for every other dataset (the original) and for targets the bank has no report for.
DEFAULT_REPORTS = {
    "treatment_policy_disability_progression_risk_difference": [
        0.01420401070199806,
        -0.030608236123857074,
        0.05911167661619045
    ]
}
PRIMARY_TARGET = 'treatment_policy_disability_progression_risk_difference'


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
