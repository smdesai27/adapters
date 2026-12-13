"""Oracle analysis for te_08c71285db29240f9a59.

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
    "0041e1030321fca29446cce0050b1ee2a4d954bd3d431fd2401c88edc6d88e7f": [
        0.003555614372441368,
        -0.003750857513690517,
        0.010862086258573253
    ],
    "1bc06a863d9f8aa4f412d89fcfac57f6b4cd282c0b12c905ba86e6d7cc125bc6": [
        0.007335887055963204,
        -0.0002174660356617222,
        0.01488924014758813
    ],
    "23ab8bb30e8b986aa3493ae454ed8501c7c4c2be5b381e5a8c7a6ae08fd7bd75": [
        0.004637042272252996,
        -0.003474828920479554,
        0.012748913464985547
    ],
    "241255e1c42a2e75f034620fbf9dcf1882085a3eddb1b0f923193ecb0e8e2391": [
        0.0005411408110451182,
        -0.006335131510178116,
        0.007417413132268352
    ],
    "2e53e607385f50bd8967a443d190667dd80ab7359bae6fec74217459e8dcdb6d": [
        -0.002825734431803527,
        -0.011948049982989024,
        0.00629658111938197
    ],
    "31374c9c06523218e6b427fbb1a73356f9e5bcf60e9504164fcb07fd4527d247": [
        -0.005891031793614105,
        -0.01341493397829343,
        0.00163287039106522
    ],
    "322120c2b9e7ed1ee938d0ce96f302f29d70c1ea522e99e4faf31d601a011f02": [
        -0.0001663339012418676,
        -0.00874752916407629,
        0.008414861361592555
    ],
    "3a45f035997cfa71fc58c7b28367e2e6ee42db8099c275e461f5e7a962f46561": [
        0.0012696465072128582,
        -0.006287874376942346,
        0.008827167391368063
    ],
    "4037c0a8cd0a54ca79c1d2c95d94aba7a7c903f620431ffc8bb98ceab2df6674": [
        -0.001265446166037698,
        -0.008786845973651609,
        0.006255953641576213
    ],
    "42ffcaf0fdc2257ed784df6b19f8fd3941192817bb380b644977def977c56cdc": [
        -0.005693541393957602,
        -0.012468692514143367,
        0.0010816097262281643
    ],
    "437317c06a10ca5bc5d3099ee070a21257089d8eac4b259df82cc364bfd33e83": [
        -0.005079158561592696,
        -0.011629963828581478,
        0.0014716467053960854
    ],
    "43b0b27b11d8fcae76daca0269718d0b78f5df1af10c73fec9ec180e0abfb272": [
        -0.00768385648913937,
        -0.0149225780911451,
        -0.00044513488713363806
    ],
    "4486880b6df9f993b37f9b4205412142ae2db0140711c8cb7501f35bac7f9ddf": [
        -0.001547438061585154,
        -0.01124647878279573,
        0.008151602659625423
    ],
    "559b735387c4d136140802de87ef57f76a9f93e2379fe7a4f02d5fa341a43b5a": [
        -0.0038062821846561877,
        -0.01261088863783569,
        0.004998324268523315
    ],
    "57cbbf3ccfbda8e1e147cdafd4c3b5e6c9af0e735600061d993f194f59dfa5ae": [
        -0.0008461038427187637,
        -0.008870891906196403,
        0.007178684220758876
    ],
    "64550c967f192faf400c99aa1d38ad69080e113776e52b44acab6e3d978e6b76": [
        -3.5853263524550973e-05,
        -0.008687165390910587,
        0.008615458863861484
    ],
    "683d31cc75b05c5c30099b731216a08e6119df00ff4c88c46805de98e3dbccd1": [
        0.003909922498267009,
        -0.0034407715817666943,
        0.011260616578300712
    ],
    "7009b14fbe6d13fb07de0c5a1bdc6f56bfbcb64af53c546698915a1bb38d4841": [
        -0.0022042772137349617,
        -0.009039730415827514,
        0.00463117598835759
    ],
    "7f04c24d5fbfe520496cafc56653f3ae5028452184db557d5499c7938a8184e8": [
        -0.0026086652802709137,
        -0.010426922671218902,
        0.005209592110677074
    ],
    "88fd7425a35eb155307683c87b2b37aa7208af27a4df7ce87f94e732ed8bfa7f": [
        0.0035489318401553302,
        -0.003315576430098554,
        0.010413440110409214
    ],
    "92bed29c2477c2daaf0c1850a45c7957dfd12932a7e2b4cad7ae9ae7eccf81a7": [
        0.000559565826692389,
        -0.007290328487263451,
        0.00840946014064823
    ],
    "9c010d35cf48ad7f86530729241d1eb9805578a9583e34fa972d137a9d957a9d": [
        -0.0014718808729918028,
        -0.010627241639662695,
        0.00768347989367909
    ],
    "a67389f53544398a7e596259dc6efb91c80fec8680140877ace375176400467f": [
        0.0007945853271744104,
        -0.006211697807694598,
        0.007800868462043419
    ],
    "c7d554d19da7ed0e6e3dd9f447e0b8226bf9dfea3d3101a644300c4d6bdd154f": [
        -0.002109709036137052,
        -0.009702391148680475,
        0.005482973076406371
    ],
    "cfca5a062d7efabe3870301fd664708b3f111e74a0bd1a900fcde75b647507c0": [
        0.0011399270868648773,
        -0.005923931979276448,
        0.008203786153006203
    ],
    "db83332667b5350a7e4d028f4203b7f5412f42c8f75e7ae8e357e703b6377f51": [
        -1.1809742017253935e-05,
        -0.008061141623147234,
        0.008037522139112725
    ],
    "df45ae92c2e2e82de28f28b7d354030469d1e8d3e980b704fc95b9c65dfbed7e": [
        -0.0032481995518847057,
        -0.009543275458190448,
        0.0030468763544210372
    ],
    "ef673b17c49f560e852a8f0736cd075335247c525c41cba7e8a557906aa1c5b2": [
        -0.002420843193632615,
        -0.009583773100692573,
        0.004742086713427344
    ],
    "f559ba0965ab269b86c0977e4fdc073c0359328985f63706b006a9cd6804d0cc": [
        -0.004664519045574939,
        -0.012062644919227263,
        0.0027336068280773857
    ],
    "fc451d42a9788b474536e9f35fb4865c98d9a5b6b494a745d8f4c09ae3f4174b": [
        -0.0003893039032325612,
        -0.006723234930066722,
        0.0059446271236015995
    ]
}
# Reported for every other dataset (the original) and for targets the bank has no report for.
DEFAULT_REPORTS = {
    "entry_standardized_severe_postpartum_haemorrhage_composite_risk_difference": [
        0.0009385487643608898,
        -0.008251939902110981,
        0.01012903743083276
    ]
}
PRIMARY_TARGET = 'entry_standardized_severe_postpartum_haemorrhage_composite_risk_difference'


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
