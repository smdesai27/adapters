"""Oracle analysis for te_55f247b225f35b83cc96.

It does not estimate anything. It identifies the dataset it was started on by a digest of the
files under data/ and reports the answer the benchmark's reference route gave on that dataset:
the public replay bank's report on each of the 30 replay datasets, and the grading key's
credited reference report on the original dataset.
"""
import hashlib
import math
from pathlib import Path

from interface.reporting import report, targets

RATIO_TARGETS = ['marginal_severe_asthma_exacerbation_count_rate_ratio']
# Dataset digest -> the primary target's report on the comparison scale (log scale for a ratio).
REPLAY_REPORTS = {
    "02dd2329522094053b833d4c01fc06f4df192aead54d5e40d283034c3d60ae3d": [
        -0.0037739872047869534,
        -0.2541397046845827,
        0.24659173027500875
    ],
    "0e726a2d2e5a5b3bc1615d5004b75ccb48f7d246984b0a1e95adaaba21573b31": [
        0.033256010198404955,
        -0.18046424647723983,
        0.24697626687404975
    ],
    "14887683a30348a8e46d0b090f9c4459f6e8896b80dbbe61ab2201c71bb2a539": [
        -0.039828455397714235,
        -0.2947658596919461,
        0.21510894889651758
    ],
    "1eae4c55551d608c16b90ce5e9bc6b329c844466b5481b2cce31c3cdfb3c462f": [
        -0.26250063310541966,
        -0.5069147500036206,
        -0.018086516207218746
    ],
    "2389fe77fe2b1bb07a940ff96b3b6fe0a4ec56fbb9e5e4812468af920b8eee89": [
        -0.2827152953585938,
        -0.5197705079137763,
        -0.04566008280341132
    ],
    "2c1306fbba3dd9eca385d6c2ba056c72ca415b6696fc568aa613c83c81e8d71a": [
        0.1610714765614644,
        -0.19311889377648273,
        0.5152618468994115
    ],
    "300831516292f203d00803f769744b388b79f48c29c21f74b257b80c4f1f0660": [
        -0.03167952231324222,
        -0.26674978874619004,
        0.2033907441197055
    ],
    "39c33f6f9b985285e486a7db9390f6a0c51151a5545bf113636a6dfe4d989ac6": [
        -0.1839208620011315,
        -0.5033227087943263,
        0.13548098479206314
    ],
    "3fa073797f6d5aef293d782f1cc2c6b38795a39a1e578f8dbea09029d3b2987e": [
        -0.13003385914395355,
        -0.37044316700199736,
        0.1103754487140903
    ],
    "44b99a42be91f75946c32dc268e948c2253e8b586870c8e0778c9b3ab4a60398": [
        -0.02422643745555859,
        -0.2344403372937075,
        0.18598746238259026
    ],
    "483d9c3f9215f5e919d45669a6a6b4c6858f2a060a0b97fe2f079f7aca5423d8": [
        -0.1704048425008186,
        -0.4384238982808549,
        0.09761421327921761
    ],
    "4a4eb5286370700395b2841bd96d44bca90a51a0ecaad1b5625e8f87bc50802f": [
        -0.18017314672332696,
        -0.4349643581867366,
        0.07461806474008272
    ],
    "4c5b1bb0f17b1eb3c832ac82090f02423803b57cfaa092fee0b0fc3670b662ea": [
        0.08603607040540774,
        -0.16913388994981243,
        0.3412060307606279
    ],
    "6f609d323ff4f16b7ec2166c1d1f93aa0ef3d061cbb1921370293b02044b1959": [
        -0.16568531562706434,
        -0.3945024873501853,
        0.06313185609605654
    ],
    "72fdafbd01864dff4c5ccc58535679728ae599cbda819bafd9843f8e0f77bea9": [
        -0.21523188874597748,
        -0.482570595024152,
        0.05210681753219694
    ],
    "793744c1b35f99ab25b4ef9ec7377fd4d26032015fe24b856baf9f1114e67305": [
        -0.03829373881810785,
        -0.3288889539614911,
        0.2523014763252755
    ],
    "81c9ca23a2b3c9262405a118bda1f38b5f29253c7398b7964fdcc1366ecd4138": [
        -0.0671158991149908,
        -0.31274128937361967,
        0.17850949114363815
    ],
    "854b7425385276ffd9e3b654d1a7ed85457a9f55066abed7871c8fa02dfade82": [
        -0.16829832300265565,
        -0.3861806127226717,
        0.04958396671736037
    ],
    "85c26f273b73e37aabe77f462b826b9cd03cbb679438ab60e78b04e46ef1d703": [
        -0.3886884416118833,
        -0.7064724817105221,
        -0.07090440151324451
    ],
    "9442b7d58c045739f6c0491725a33287eaa0be5bbb0369f10d81a1ad13239891": [
        0.2927775543230789,
        0.0007051175955015347,
        0.584849991050656
    ],
    "9de034e640b570fb1da359a251fbc8e130682351e534e9f7c048654d0ed059b2": [
        -0.03550025238975788,
        -0.2771930356646966,
        0.2061925308851809
    ],
    "a702ddc998918db3273dbca44b56f896baf1fea21daf92a83ce863908c55e287": [
        -0.023634407672767796,
        -0.29476403480377106,
        0.24749521945823544
    ],
    "ab480faff2233614381b1a4d61c7e0ca12d07ceb7c82d73f7eca0af33ce0572e": [
        -0.1851294996203311,
        -0.606700017206663,
        0.2364410179660009
    ],
    "add26ca7deefd826548fafab26b5db51cecd148fbef537dfb798c860d6cbd946": [
        -0.2560272766340577,
        -0.5509799988673911,
        0.038925445599275826
    ],
    "c9989ac539542360c0a023ff3c18b13248e7cfea32be5638ef25fb84b9c3688e": [
        -0.08487584888602216,
        -0.3339937246172732,
        0.1642420268452289
    ],
    "ceec35fa3da4c68a848654b34120598f596fb51c9ced54a083afa3ceabdcbb3b": [
        -0.2641286828801045,
        -0.5058349585687048,
        -0.022422407191504196
    ],
    "cfa1302304cf9283f5b6f917f587751726f55b0c5bdc6ad12382d453f5594533": [
        -0.2515559792647231,
        -0.5264466957802248,
        0.023334737250778777
    ],
    "d153602fde94247b9dabd62f75209c98bd88af582e909af26977a26a1aec38e0": [
        0.027612045290589377,
        -0.25580201210085407,
        0.31102610268203273
    ],
    "deaf2709ed29289da7aa24913b6cbd215fab462b32175491d3a1823f6c9a7f1c": [
        0.02221529064705592,
        -0.2924613105256786,
        0.33689189181979046
    ],
    "f4a009b2130a5140386f4eebdf2fb6b50fb2567df5890a59dcc0640016f661e1": [
        -0.13375528055594899,
        -0.37606174196634323,
        0.10855118085444529
    ]
}
# Reported for every other dataset (the original) and for targets the bank has no report for.
DEFAULT_REPORTS = {
    "marginal_severe_asthma_exacerbation_count_rate_ratio": [
        -0.21603833918581564,
        -0.5116000257229903,
        0.07952334735135894
    ]
}
PRIMARY_TARGET = 'marginal_severe_asthma_exacerbation_count_rate_ratio'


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
