# Recover the external reference tables

The public archive omits ten raw third-party files. [The original manifest](source/table_sources.json) records their filenames, public URLs, byte counts and SHA-256 digests. The script restores the three O2scl HFB tables, two LISE++ tables, three HFB-24 text distributions, AME2003 and AME2012. Use Python 3.10 or later from the package root.

For an offline restore, point to a directory containing the original files directly, for example the source folder from the complete local bundle.

```bash
python restore_inputs.py --from-dir /path/to/complete/source
```

Alternatively, retrieve the missing files via HTTPS from raw.githubusercontent.com and amdc.impcas.ac.cn.

```bash
python restore_inputs.py
```

The script verifies existing files, stages and checks the missing inputs, creates absent files exclusively, and reads them back. A mismatch stops the process. Preserve any differing file separately and investigate its origin before retrying. Do not edit the manifest to accept a different edition. Once all ten verify, follow the main README to reproduce the numerical audit. The [test log](restore_test.log) covers offline restoration. Network availability can vary.
