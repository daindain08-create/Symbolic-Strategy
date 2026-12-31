# 記号攻略論 — 比較のゼロ和投影と戦略的閉塞への再帰的過程

[![Finite checks](https://github.com/daindain08-create/Symbolic-Strategy/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/daindain08-create/Symbolic-Strategy/actions/workflows/verify.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23437304.svg)](https://doi.org/10.5281/zenodo.23437304)

[dinastand](https://orcid.org/0009-0008-5871-5451) · IHATOV RESEARCH LAB · [Research page / 論文・日本語資料](https://ihatov-research-lab.skillfulpecan32.chatgpt.site/publications/symbolic-strategic-dynamics/)

Test A runs two distinct samples of 20,000 cases each. This ZIP groups four unchanged Zenodo files. Only the temporary R0 copy redirects output. 2実装を別々に検算します。出力先の変更は一時コピーに限ります。

## Reproduce / 再現手順

Linux · Bash · Python 3.12 · venv · NumPy 2.3.5. Run from the repository root.

    cd replication
    tmp=$(mktemp -d)
    python3 -m venv "$tmp/env"
    source "$tmp/env/bin/activate"
    python -m pip install numpy==2.3.5
    sed 's|/mnt/data/|./|g' symbolic_strategy_testA_independent_R0.py > "$tmp/r0.py"
    python symbolic_strategy_testA_implII_CREA.py > "$tmp/crea.txt"
    cd "$tmp"
    cat crea.txt
    python r0.py
    python -c 'import re,json; d=json.load(open("symbolic_strategy_testA_independent_R0.json")); assert d["N"]==20000 and list(d["failures"].values())==[0]*6; assert re.findall(r": (\d+)","".join(open("crea.txt").readlines()[:6]))==["20000"]+["0"]*6'

[Scope and original instructions](replication/) · [Archive](Symbolic-Test-A.zip) · [SHA-256](ARCHIVE.sha256)

The checks reproduce finite computations. General claims depend on the arguments in the paper. 有限範囲の検算です。一般の場合の証明は論文を参照してください。

## Citation and reuse / 引用と利用条件

dinastand (2026). *記号攻略論 — 比較のゼロ和投影と戦略的閉塞への再帰的過程*. R4.2, Zenodo. https://doi.org/10.5281/zenodo.23437304

See the [Zenodo record](https://doi.org/10.5281/zenodo.23437304) and original notices for terms. 原資料の利用条件を参照してください。
