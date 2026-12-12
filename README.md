# PCDoctor-AI-Diagnostics

Synthetic hardware anomaly detection using Isolation Forest. Not a failure prognosis or real-device diagnostic.

Independent AI-assisted portfolio prototype, not affiliated with THIRDWAVE.

## Run
```sh
python -m pip install -r requirements.txt
python -m unittest -v
python app.py
```
## Architecture
```mermaid
flowchart LR
 A[Input data] --> B[Processing engine]
 B --> C[Results]
 C --> D[Evaluation]
```
## Evidence
See benchmark.json and test-results.txt. Local tests only; Docker and hosted CI not executed.

## 日本語
個人学習用のプロトタイプです。実行方法は上記の通りです。実機での検証は行っていません。テスト結果と評価結果は同梱ファイルを参照してください。

## Interactive sample

[Run in the browser](https://pbalachandra123.github.io/demos.html?project=PCDoctor-AI-Diagnostics) · [Watch a sample run](https://pbalachandra123.github.io/clips/PCDoctor-AI-Diagnostics.mp4)
