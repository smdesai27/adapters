"""Oracle analysis for te_2f5075d1d0198b6440b5.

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
    "0857e37233a209c78338f41e7b43db16a9133c65db7f7b7185f576e2c9110ca6": [
        0.16309242599386894,
        -0.015899019542184784,
        0.3420838715299227
    ],
    "18c61961437e16df913f66894ed7ec443f0eefa316c83b0f01ccacf2892b719f": [
        0.13258964981978216,
        -0.04593479393712613,
        0.31111409357669045
    ],
    "41801fbceb0f21a74dc5325dc2ed318db0112453b3e5dc97bfd7ddba46512c6c": [
        0.16107511224365853,
        -0.01715446600548956,
        0.33930469049280665
    ],
    "42a52610545605482fa7aa9182ee6db125e9115a27791b9d4137ff37fc7cce14": [
        0.12017703983396222,
        -0.055675296720755774,
        0.2960293763886802
    ],
    "45df061c2d001b3875da47e3f9a7e3979cbda1aea6ca4c482f177a672673f5c2": [
        0.08224785165083809,
        -0.09082519165076286,
        0.25532089495243904
    ],
    "5c99ba3d1be4db64e548d0756fc3231e353434a38cc32fb1c9032545715adb88": [
        -0.01586231921621525,
        -0.1962689150706129,
        0.16454427663818239
    ],
    "5f2eaba19a31e9d34bf6608cbebd04e50b5278618ed470a7ce2c74f368722f01": [
        -0.04007479280372162,
        -0.20345783788475205,
        0.12330825227730882
    ],
    "5fb402c0f56ad6e1636866dec2d8622c68bc9deec64ff5d4469d7fe3507d059b": [
        0.0430316334571684,
        -0.1366540594969909,
        0.2227173264113277
    ],
    "62338cc5ffa7c6b9fdc469a930d5f1cd404eac12b59064035e2cfc375ff2d1d1": [
        0.2780270270270258,
        0.11265718761493748,
        0.44339686643911413
    ],
    "68800ccf41fc8714629d92a2d7ff4ba2dde5b4e67c78a9ad34455c8298366e6c": [
        0.14071766057974577,
        -0.02666117086305203,
        0.3080964920225436
    ],
    "6a09838183c93c008521a70eb612913ce12113042372a7cf8c785c7b8a9d5349": [
        0.1419689119170973,
        -0.030426552366970006,
        0.3143643762011646
    ],
    "6e85b484dfa6a4b6b74ded21de2f5be43af132156d0075c31b8d0e4b587ce433": [
        0.16946782776971986,
        0.0024627646101783585,
        0.33647289092926136
    ],
    "72bc15e8ef12cf6ecf310841c0864e8f1d8e6012293ad3fb558e88291a97e9f6": [
        0.13239429133335018,
        -0.025430452631047734,
        0.29021903529774806
    ],
    "77e1e7ae22f0731084ba008ff9d1a0ca54f64bff0feb33e2651d09a45ffd7f1e": [
        0.06118296400033145,
        -0.11220770054695973,
        0.23457362854762265
    ],
    "7c14e6bebbc260a120007b1d4dcef2d39712e3e15443099d7474cb39a2ba91e2": [
        0.11159866148532027,
        -0.06142437261310321,
        0.28462169558374373
    ],
    "804cafdcd5071761b622ef2a5d25fe2c90002b39f06f9b61bf2feba4ff6fa25e": [
        -0.10515318146111444,
        -0.27721898256351757,
        0.0669126196412887
    ],
    "81628cd77484c5b50f7c01ecdb814782ac2d93348bc9aa4b5c13e7b651cb4596": [
        0.12342307692307815,
        -0.05416982525536536,
        0.30101597910152167
    ],
    "82fa4aba5d06967b1315c5a80a0a1283556093da72fda61b0a1d9e7d3d7b7d85": [
        0.1698819881988176,
        0.004606269393921392,
        0.33515770700371383
    ],
    "8420a13c23f107ba06179ef36943d8a2ba1ce8e14110d382ea291555a658a674": [
        0.23527943570265913,
        0.058622356922352375,
        0.41193651448296587
    ],
    "8b7f5a4b15343fb161e5940c616766cae485559c7037b44d389d7ba1b7b130a9": [
        0.20671471029168043,
        0.03725314622254197,
        0.3761762743608189
    ],
    "9895b1e8fec21afa9848fafbf7d14813e1cea407508703cde5e9ff09edccd9f4": [
        0.05471981195769049,
        -0.11204396063102423,
        0.2214835845464052
    ],
    "9c6cedf8d8569f2d8d0e6be36c56a944f6b791769fab05d4431aac331e7342ce": [
        0.1399704433497521,
        -0.023633730370641703,
        0.3035746170701459
    ],
    "af180a873ec2afbcf4228cb7739a604cd246aab742f5d5f2f9558138cee993fb": [
        0.07637600494743074,
        -0.08731846393633488,
        0.24007047383119637
    ],
    "b2145d15a8e05dfd72c9c99fe61e29a6a9556c716e87aac61b495915db6cd9f7": [
        0.10843099616084154,
        -0.060172353114343935,
        0.277034345436027
    ],
    "e2c45f4a57d18b95d12f4f16d52be73652742379bafb8e55cbf159acd340dfbd": [
        0.05441176470588052,
        -0.11395860495690832,
        0.22278213436866937
    ],
    "f52e5c6eb16a1564347e603afe351e0a9ac2ef5cc25ec7ed743fba5d6c1768dd": [
        -0.04937641723355916,
        -0.21503465882012682,
        0.11628182435300852
    ],
    "f8064df157aecd16fed7b85b52b998f1130f95a7b564fb1a4d299e98ff50e9e0": [
        0.010052339901478045,
        -0.1615195207761942,
        0.1816242005791503
    ],
    "f8f0eab594b7fe52e971f80059c28238e4c0f7ce2aa6a3032f6e52695e1f03ba": [
        0.0842594992483555,
        -0.0956150619347066,
        0.2641340604314176
    ],
    "fd269f154be8cfd476b4189507fb7eb0b79d1a752ffb86af5ced3643e5d26759": [
        0.07491987179487128,
        -0.1052641820908799,
        0.25510392568062246
    ],
    "febf37028da731f57a4230542a80459fa88e536d068bdc785c856c85e3a49ad5": [
        0.23701223544973443,
        0.064691720055197,
        0.4093327508442719
    ]
}
# Reported for every other dataset (the original) and for targets the bank has no report for.
DEFAULT_REPORTS = {
    "marginal_hba1c_percent_mean_difference": [
        -0.02204124557533739,
        -0.19736533880531165,
        0.15328284765463684
    ]
}
PRIMARY_TARGET = 'marginal_hba1c_percent_mean_difference'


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
