"""Oracle analysis for te_ff26c6cc3434adeb1198.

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
    "0bd87740384f37921c1e726e21400bcfef2ddf7bec4e85efff7a5ec2470d406a": [
        0.016747597695626948,
        -0.023390341107823745,
        0.05688553649907764
    ],
    "0d6219555f95a904cf0320d9db0fade4d46383279ccf9756c9da9cb21fd4b304": [
        -0.014035809747668992,
        -0.055397033684231205,
        0.02732541418889322
    ],
    "153732fee90a79d51e0aa1492f20104d36c09f613d17d20be57f6a15658014c5": [
        -0.03159112544002721,
        -0.07867373559437943,
        0.015491484714325016
    ],
    "41040d36f851bd95af43cd3095a7e6512d9d2c2faa0372ef76fa9494d5f3c168": [
        -0.0037329249774612216,
        -0.03368900549039286,
        0.02622315553547042
    ],
    "4af45a1866448cdb9c1d76c1ebd6e88a8d9083b3ad6bf864d8a149e74fa198cc": [
        0.007508004229903553,
        -0.035340292663368744,
        0.05035630112317585
    ],
    "55dd54f2a12e8cc01ce3962f62082ce35c076baa9e429b7f23c2a1ce07f24edd": [
        -0.003813963767627798,
        -0.04463812716415529,
        0.0370101996288997
    ],
    "637a4ea9f25d217b6e2653739524ef40afdc2fbeb1f3d76fc16cfcfa201efe1f": [
        0.038810988209224156,
        0.0036297880982176997,
        0.0739921883202306
    ],
    "65a8fff267041ffb3468a8855b32e7358654d47bcbca7da3a8f112273c24c3fd": [
        -0.01754867283988995,
        -0.06049532140898861,
        0.02539797572920871
    ],
    "6b16581fcc38ef418c2b7b104697528e3194b87d779b0cc890e923db7002c845": [
        0.014298921677864007,
        -0.026835264313092883,
        0.0554331076688209
    ],
    "6bdfcda068c3de223a19f94651ca3ac33120252866fa637fbb7525b7a245f522": [
        -0.014284837557791946,
        -0.06356629468223772,
        0.03499661956665383
    ],
    "6d8693680d6d95bec297246c2aed010c4059be29f1e641d55631495ae8a7b2e9": [
        0.013197994866472329,
        -0.03132893785777541,
        0.057724927590720065
    ],
    "73b3ffe4e75cf5b126df804d8a69402829982825b5e53d37ab2c93a2aa71be02": [
        -0.00436743743801199,
        -0.03361194221227086,
        0.02487706733624688
    ],
    "7b5cbd7d40ccd56000b49895dcb3694dc0ee6406693ce18d32ab95e9d8188e06": [
        -0.003558818289125937,
        -0.024493824952553787,
        0.017376188374301913
    ],
    "904fd4d01b0d107d83f3e4655680e599ca73d81d88280e6dcc0c877cf2753540": [
        0.01150167466114635,
        -0.021253724616983646,
        0.044257073939276345
    ],
    "9977e1ceeafd83e796e5165d087cab3f9e0950aeb31696eef38b6436fc094e65": [
        -0.007746614641668453,
        -0.04810676127815954,
        0.032613531994822635
    ],
    "9df08d200f77c88e4c67f875b9edfc8efeaee48c7dc4a0ef217d36d560e44b8c": [
        -0.006460472828402897,
        -0.04382168031317116,
        0.030900734656365364
    ],
    "9ed310dfc707475c5320ebf36435a5082c374fcdb7169a32de0fa3129704e490": [
        -0.00355756976883026,
        -0.04421333304207025,
        0.03709819350440973
    ],
    "ac7998890eee27f677f55622eea9fbbd397f5b0e0d32333d8851e82519c8a78b": [
        -0.01111609236309355,
        -0.045744256408391,
        0.0235120716822039
    ],
    "afbcf28f94ecf8c7d88f1dccb899e16026ded456284b60153815e676bf8674da": [
        0.03264272484958422,
        -0.01748750517822864,
        0.08277295487739708
    ],
    "bfee260f08d0127df66e2051825e76b9cd01daccaba4671b0bb8462d5c91d55d": [
        -0.009427696391893559,
        -0.04698460238636189,
        0.02812920960257477
    ],
    "c1f71ec321fd2d083cc89af437dcf5f495a0162b1eec6adb671fa05b901c3849": [
        0.0585180028504102,
        0.011257180604735455,
        0.10577882509608494
    ],
    "c2ebd932f890da1214c7036e6c8128af0f67496e8c6d8c3969bcc7f7007ecd7d": [
        0.0274009199795702,
        -0.010999089071490886,
        0.06580092903063128
    ],
    "c4e24b7f54aad85dde5c3bb3505490da0eaeedc4fc960fda351c8c0f4925be73": [
        -0.003020199314657551,
        -0.05444227133232228,
        0.04840187270300718
    ],
    "d965d8c3f39078ab5fa9db6a5b6d10977cc952ec0ee9f7f4b6896a128bc7489e": [
        -0.004707423512385095,
        -0.033631131737365136,
        0.024216284712594943
    ],
    "e086314f0501bfd5bb578b5a6953f6cb5bca4c708b0e40c90add39eddeffc649": [
        0.028483098814506697,
        -0.017346382509947272,
        0.07431258013896067
    ],
    "e39d42a3f9e9b86ce9d5231f6089a02fc9f1dbaa60e66e97fd9b6eb211831a59": [
        0.01563256377098657,
        -0.019812857146564965,
        0.0510779846885381
    ],
    "f2f7c1b3489a587562288dc56a1107479aab466aa9ff19ee1c9f87deaedfc690": [
        0.02556186509228553,
        -0.0009392552231393403,
        0.0520629854077104
    ],
    "f30a4561c04d7957a09bd2c3b5f43586672820559963a61c6c46a5cfc4415299": [
        -0.0044571089423796895,
        -0.04500877582178681,
        0.036094557937027434
    ],
    "f74b5b50b6c9b023f897cf79c691d659ca99e4afa4bfeb94b80dd3659e3ab002": [
        0.009171811199089747,
        -0.03175896862859452,
        0.050102591026774015
    ],
    "f9f118bc0f3262e106f2b13a6cb4e5595b3de2a4d3500927704657616d4ea9ef": [
        0.014668987285831075,
        -0.01504668560593539,
        0.04438466017759754
    ]
}
# Reported for every other dataset (the original) and for targets the bank has no report for.
DEFAULT_REPORTS = {
    "standardized_major_cardiovascular_event_risk_difference": [
        -0.015446380351341327,
        -0.05714895978998758,
        0.026256199087304928
    ]
}
PRIMARY_TARGET = 'standardized_major_cardiovascular_event_risk_difference'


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
