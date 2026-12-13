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
See benchmark.json and test-results.txt. See the separate local snapshot command below. Docker and hosted CI require independent verification.

## 日本語
個人学習用のプロトタイプです。実行方法は上記の通りです。実機での検証は行っていません。テスト結果と評価結果は同梱ファイルを参照してください。

## Interactive sample

[Run in the browser](https://pbalachandra123.github.io/demos.html?project=PCDoctor-AI-Diagnostics) · [Watch a sample run](https://pbalachandra123.github.io/clips/PCDoctor-AI-Diagnostics.mp4)

## Local read-only command

Install from this repository with `python -m pip install .` and run `pcdoctor --consent`. This separate console command samples CPU, memory and system volume usage once. It prints JSON locally. Values at or above 90% trigger review. It makes no repairs. Disk usage does not measure disk health. Virtual machines and containers may expose host-level metrics.

The [Linux sample](evidence/linux.json) and [tests](evidence/checks.txt) cover one execution environment and 30 threshold cases. Windows and physical hardware validation remain open. The synthetic anomaly model is separate.

## Desktop preview 0.2

Install with `python -m pip install .` on a machine with Python and Tk. Launch `pcdoctor-gui`. Choose Read local metrics to collect a snapshot, including the hottest reported sensor if available, or Save JSON for a new local report. Sensor availability varies by OS. This is a Python wheel, with no standalone Windows executable. No remote telemetry or automatic repairs.
