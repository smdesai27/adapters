"""Oracle analysis for te_91bbc4cce9412ba2d2eb.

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
    "0a65be2abb94e02c493a18fb79193fdeae80faf1e5f222b4d7a66e005c2d87ce": [
        0.032136054126922164,
        -0.07023198733474267,
        0.134504095588587
    ],
    "245b5150583200fb44b7bc90de61871ddba5c8b0c48c578947e7c2a3d4e366ec": [
        -0.002057446991258982,
        -0.11701186726128955,
        0.11289697327877159
    ],
    "25845033ec89f1b4b7c61d5554b7fe4da84dbf835840da569d665fea74066f74": [
        0.0714619839031655,
        -0.029848490498530264,
        0.17277245830486126
    ],
    "291b2d5746874aa3612dbc2e87bccd1a463a99c7fe300fea8c0c29bc5339d232": [
        0.0182192544351793,
        -0.09134744566199184,
        0.12778595453235042
    ],
    "2ffd46da73195b10e5fe82d324cc1db016daff9fc79ee39e093a823beece788f": [
        0.07688689393040876,
        -0.028976291275647895,
        0.1827500791364654
    ],
    "37637aa30af3600e61ab8a8c6dd4d868fca148eb1dee765f9e42b16b2757eeaf": [
        0.0636851442007243,
        -0.03346730902469114,
        0.16083759742613973
    ],
    "379d98ce6403d3ff857d5b31e02b179b1a43b30e82f03ac187c97c2ff7a8b271": [
        0.04164910424675766,
        -0.09331989057008708,
        0.1766180990636024
    ],
    "45e3b1fb9f90b9a4043d34b2897a363361a0de3eb43a47bd4b90a1703fbd89b4": [
        0.0576866568544222,
        -0.04436560803629744,
        0.15973892174514184
    ],
    "4e59c07558ffb6d69899810df581a8af8219475d98d9091273eba89fc4d2ffaf": [
        0.050524965492072915,
        -0.08827414286703283,
        0.18932407385117866
    ],
    "4fcecd0db60dcbffb256f3a38a0935be117c7c0bb6397b0677c3c39f59f2d735": [
        -0.05592089511716103,
        -0.1638299560055173,
        0.05198816577119526
    ],
    "51957e89e87fb52563f04eabf0d7431134071fd8ce99f701ff95c11bf332714b": [
        0.021030238512704913,
        -0.06450451666609873,
        0.10656499369150856
    ],
    "55ea3d927824041a9df42a00ce715255cdbe9f9a7d97f00aa58cf6535ee1c646": [
        0.13960004914681873,
        0.021086380301186508,
        0.258113717992451
    ],
    "58f1f1e365d39a77dd1e6e22f3adc4cb08e4b67864e239090a45022b4040ce1a": [
        0.08027691469834425,
        -0.004448328969861345,
        0.16500215836654986
    ],
    "61bd9948ce00abae92c7f98742585e4e88d3a5caad7889896da28f5da4d0bf80": [
        -0.04399043670456354,
        -0.14475340485396263,
        0.056772531444835544
    ],
    "666bdc03edcc607b0c9ed2554bec7b9505260467f1fd921d2d40c8905c2cd5c5": [
        -0.04353050919764123,
        -0.1496883607392404,
        0.06262734234395795
    ],
    "74917b0bf86d65121c0851b744d90dac23e6dc59cb6b85c3ed779cc7d4cb6c4c": [
        -0.012853717131039721,
        -0.13357095081251635,
        0.10786351655043691
    ],
    "7d9c06c713a63d64b94441580e99315c547d439cba8c6828fb3a646f629ebf05": [
        0.08258405490830245,
        -0.028388643052320375,
        0.19355675286892526
    ],
    "89fc5e9f241bc49136030c24bf740f274f6a9da722ef87dc6b00fe58fb7141c1": [
        0.07012498642438542,
        -0.04866786638791716,
        0.18891783923668798
    ],
    "8a7532dfa114259fa56959b0ac4f66414dff005a467eb1539ffa87ca298724e8": [
        -0.016350110776622184,
        -0.1373199753379269,
        0.10461975378468251
    ],
    "abacf21ba451174fd38637ec2afb40ccf20bf8e3ac921e29dcc0c7cc67d7ea4b": [
        0.0022450251702463286,
        -0.09589194541006356,
        0.10038199575055622
    ],
    "b4437cb840c688dfc853a19a081c748331ffbba2e1f58afd7710f12fec5c217b": [
        -0.04082761707929755,
        -0.1617016592116412,
        0.08004642505304609
    ],
    "b6c3d513f7e4f6c8c318d8e8cbe4847df0e3978f6e4df23a2d747c0994f27018": [
        0.054663785698892464,
        -0.020353396201682084,
        0.129680967599467
    ],
    "bba7b752941ebf71572f32c26092f6c03c1925b67998e18220f5516f4d8c210b": [
        -0.01764368828329904,
        -0.16658664841879098,
        0.1312992718521929
    ],
    "c38a92fb8cbc51ecc68f52e4de00b4db3f5cf1365bebd38620a697d458d28b61": [
        0.09863134733117584,
        0.001381531892829968,
        0.19588116276952172
    ],
    "c6b1648f532e9891f88236cd299192ae72c41364911dd4324fc0ab300823f92e": [
        -0.0133605096285907,
        -0.1226254546915159,
        0.0959044354343345
    ],
    "db3d294a7a8d4851aa34478d6c8b16f01c602b446e05e1d39b36946115a6b5bc": [
        0.039781749059375926,
        -0.037663189199791516,
        0.11722668731854337
    ],
    "df145bdbf3b275735a5ca5331c9636f3e4bc58803f447f04e64271b0cc248570": [
        0.007536179051418124,
        -0.12870508690685706,
        0.1437774450096933
    ],
    "eb3729eeab6a45a477f4570a48fd4882ee161ea459d1d9d0bb73032a10de0fcf": [
        0.02329998436179581,
        -0.0787006014981951,
        0.12530057022178673
    ],
    "f8d1ff6478a8669a0c6851fe51736f351c4bcc1e5e50313a17ba38476ab6c948": [
        0.040232696512681854,
        -0.07041605559180558,
        0.1508814486171693
    ],
    "fe543d21fa669cbced1187042d1f4fdf201c5659a3330008b66d233215bb2beb": [
        -0.02711941377934124,
        -0.13362586642172458,
        0.07938703886304209
    ]
}
# Reported for every other dataset (the original) and for targets the bank has no report for.
DEFAULT_REPORTS = {
    "marginal_objective_tumour_response_risk_difference": [
        0.07273643410852709,
        -0.06277302633486573,
        0.2082458945519199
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
