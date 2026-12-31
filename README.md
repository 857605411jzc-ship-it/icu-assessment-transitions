# ICU assessment transitions

Python and SQL for studying changes in arousal, repeat assessments and competing events in intensive care. The MIMIC-IV and eICU analyses run separately.

## Source and tests

Use Python 3.13 in a new working directory. The readable source files are stored as text in `setup_source.py`. Running it checks the individual file digests and writes both `src/` and `src.zip`. No network connection or clinical records are needed for extraction.

~~~sh
python setup_source.py
python -m pip install -r src/analysis/requirements.txt
python -B src/verify_all.py
~~~

The dependency versions in `requirements.txt` describe the analysis environment. Once installed, the checks run offline. They cover file integrity, upstream SQL, synthetic timelines, competing events, medication windows, hospital coverage, marginal risks and gradients. They do not reproduce estimates from restricted records.

## Data access

Obtain authorised access to [MIMIC-IV 3.1](https://physionet.org/content/mimiciv/3.1/) and [eICU-CRD 2.0](https://physionet.org/content/eicu-crd/2.0/) separately. No clinical data, fitted results or patient identifiers are distributed. The software licence does not confer data access.

Run all analysis commands in a protected working copy outside a synchronised folder. Use absolute paths in place of the capitalised arguments. Keep raw files, caches, temporary files, logs and outputs in the authorised environment. Some scripts write aggregate files alongside the analysis code. Use a fresh working copy for each run.

## MIMIC-IV

`RAW` contains the `hosp` and `icu` directories with compressed CSV files. `PRIVATE` is an empty working directory outside the source tree. The derived concepts require substantial memory and disk space. Run the following from the directory containing `src/`.

~~~sh
python -B src/analysis/extract.py --root RAW --private PRIVATE
python -B src/analysis/derived/build_cache.py --root RAW --private PRIVATE
python -B src/analysis/derived/scores.py --root RAW --private PRIVATE --cache PRIVATE/upstream.duckdb
python -B src/analysis/derived/scores.py --root RAW --private PRIVATE --cache PRIVATE/upstream.duckdb --part verify
python -B src/analysis/unit_check.py --private PRIVATE
python -B src/analysis/prepare_features.py --root RAW --private PRIVATE
python -B src/analysis/analysis.py --private PRIVATE
python -B src/analysis/recorded.py --root RAW --private PRIVATE
python -B src/curves.py --private PRIVATE
~~~

The main analysis writes `primary.json`. The interval estimates in `curves.py` use that file for internal consistency checks. For separate cohort, medication and follow-up summaries, use `python -B src/analysis/core/main/scan.py --root RAW --output SUMMARIES` with an empty output directory.

## eICU-CRD

`EICU` contains the compressed patient, nurseCharting, treatment, respiratoryCare, infusionDrug and apachePatientResult tables. Use an existing private temporary directory for `SCRATCH` and a new file path for `OUTPUT.json`.

~~~sh
python -B src/analysis/external/scan.py --data EICU --scratch SCRATCH --output OUTPUT.json
~~~

## Licence and attribution

MIT. The [MIT-LCP DuckDB concepts](https://github.com/MIT-LCP/mimic-code/tree/main/mimic-iv/concepts_duckdb) retain their original licence in `src/analysis/derived/sql/LICENSE.txt`. The accompanying `upstream.json` lists their SHA-256 digests.
