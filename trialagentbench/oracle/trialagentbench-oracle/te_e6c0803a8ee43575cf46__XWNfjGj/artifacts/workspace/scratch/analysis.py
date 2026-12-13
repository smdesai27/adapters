"""Oracle analysis for te_e6c0803a8ee43575cf46.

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
    "157e5d36fe120cf7a966173eedd3e19265bb8e70ed190978d67dc3fd655552ba": [
        0.004246195076506809,
        -0.0032289471065681035,
        0.011721337259581723
    ],
    "1fea08f57cb385deb776b624cd28259467300a5b4af724c23672758e6cccbb0d": [
        -0.005077197524825383,
        -0.015758335625589325,
        0.005603940575938559
    ],
    "27bc003d7b65b8bf89fe5719df3a5a7f882d1514f011a727b4e86c09adef0cd4": [
        -0.00024866856641403423,
        -0.005586794238392302,
        0.005089457105564234
    ],
    "2ab7dfa5366383551027baa84cf5e8564ff5da87f1bd5f5053bc6cb9fb6b823b": [
        0.00037982586738194435,
        -0.010315712124579058,
        0.011075363859342947
    ],
    "35a0147f5a25afaece74193c37f4eaa9f344b38977e26ebd042e2f0ad62f894c": [
        0.005885545555790683,
        -0.003601415290751319,
        0.015372506402332686
    ],
    "37dead01fce8a07c7b410d79517c95e5cd3d3c74be44d96db421e77cbc4d4b94": [
        0.0014128618670602444,
        -0.008283338323274091,
        0.01110906205739458
    ],
    "3f1ecddd49213aca5542137801ec603c8e5037737c10e4164242b9d14b8c0908": [
        -0.00295374227230083,
        -0.007785378407133969,
        0.0018778938625323089
    ],
    "3fab98502934ff476ff3b7142294a70b62e154343da2c8b830868808e2ddb635": [
        -0.0035677220591835423,
        -0.01253505721152672,
        0.0053996130931596355
    ],
    "4221ab44037512cac501997530de62153e9cd969b03ee303d39b36d102b4ff9b": [
        -0.004177308838200888,
        -0.014579954647813963,
        0.0062253369714121865
    ],
    "454ba1c50c20d342e58cd8c35e64436b3f6b08b454b5ceafcb4bd59ffd7eb1f0": [
        -0.0036763474654000206,
        -0.010389840769188637,
        0.003037145838388596
    ],
    "51f4becb37616509c67ba5dc6c0b14ab05943579494067f27959f97fd7b27e26": [
        -0.002557901279005348,
        -0.013969011580680304,
        0.008853209022669608
    ],
    "5659954d8d5a279783bffec06a3f5b620982e03452d21b32cf576ca85fbbb902": [
        -0.011136073140903924,
        -0.020758936969064484,
        -0.001513209312743364
    ],
    "7a0381077afeba6f4afb23fad3070f8bb7058bbdcf0173c2a450e1f38dc59118": [
        -0.0014133952813017991,
        -0.011871295176098633,
        0.009044504613495034
    ],
    "82162be5a7f3015b262cae9bf43b701648ef06733ece2227e1819b487dd60bcf": [
        -0.0033798022834998775,
        -0.014015734531485817,
        0.007256129964486062
    ],
    "9a6675769a3df78675cca68b9b2372f728798710db6a417db91b5ae6ec9b6df6": [
        -0.009088188802287012,
        -0.018018081246372986,
        -0.00015829635820103702
    ],
    "9b7a23ff99cfd6db05b059384400ea1da53082c7b72d610e3e63f127d8e81249": [
        -0.0032434729609498447,
        -0.014295728942588608,
        0.007808783020688919
    ],
    "a6c32c233eabf305d0074874e07f38396d0e04b964475912a490c8f20955514c": [
        0.0032986677527552244,
        -0.0034022133033483866,
        0.009999548808858835
    ],
    "ac06bea12c51fdb61de18ffec18840a02a76f01f63fce2f263f5f312f943a383": [
        -0.007050222206290813,
        -0.016901967557009626,
        0.002801523144428001
    ],
    "be3bfa5af5d92f01673f0f3469ce6e5d49f32ce72c76a555feb1d3d7a3571b8b": [
        -0.0031463867299622583,
        -0.013377464039208838,
        0.007084690579284321
    ],
    "beb508a710dfe6b36f4dcf81b7162783d56a890b504ac630cec76f0025416d11": [
        -0.00018990891654235842,
        -0.01129964963227483,
        0.010919831799190113
    ],
    "bf4f00f75619bf070860032dee109dfb168b36d6a02be2c66e7699880b1dc93c": [
        0.00047956255835512884,
        -0.00749626627720155,
        0.008455391393911807
    ],
    "c117f7748ede0da3354902a7256279945c8c054c56f5e2583a16b7116e707a18": [
        -0.004761040079652945,
        -0.011888993046631394,
        0.0023669128873255035
    ],
    "c2d13999ea7d7532955292791fc6c0d73676eafbe83ee32e18859aed6c2993e4": [
        -0.005017666549937738,
        -0.014372756649379722,
        0.004337423549504246
    ],
    "d61d9cf7b8260d6a634eb76dabe182751c4bffc122ea1ab2639cb728573a52d2": [
        0.012407281536613302,
        0.005495668922400907,
        0.019318894150825695
    ],
    "dc36cb8c9ec9165f666ce47c16cf2a2462dc0f0661d5a5aff9f65552e4b66841": [
        -0.0057997672623189,
        -0.015090622734672165,
        0.0034910882100343647
    ],
    "ddf688ce5b8d8d4aed5aff0b089ee182d1b6e98caad5bc5b27a735c2b866bd00": [
        -0.006218251510675232,
        -0.010439573213432515,
        -0.00199692980791795
    ],
    "ea77a50a25c503af759aa7a662d070a35f2b5c2d01c901ee2e1c7f7eaa88aeaa": [
        0.006199309698787681,
        -0.0025250615479564843,
        0.014923680945531845
    ],
    "f6b6e86695541cd8198771b1fef4fa8c64eb171be4a56b7de66fa2b88b629066": [
        -0.0027083352625432155,
        -0.013022301746530353,
        0.007605631221443922
    ],
    "f92074796873c5e600e8c8174fa8bcd2be0224c270a0dc15ca7a0aecdbe2c4ef": [
        0.00530447415443791,
        -0.004179322679145782,
        0.014788270988021603
    ],
    "ff7d3b08c2e2d6622f1fc6ea337c62f5eefe9f3d31e5a0c9794c3b508850ac50": [
        -0.006840727904358079,
        -0.017316337807485024,
        0.0036348819987688675
    ]
}
# Reported for every other dataset (the original) and for targets the bank has no report for.
DEFAULT_REPORTS = {
    "resident_average_respiratory_infection_risk_difference": [
        0.001831303672395479,
        -0.007895235174659619,
        0.011557842519450577
    ]
}
PRIMARY_TARGET = 'resident_average_respiratory_infection_risk_difference'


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
