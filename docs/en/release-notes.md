# Banff Processor release notes

## 2026-December-17 (Version `2.1.1`)

* Use new `join_arrow_tables()` function with pyarrow backend
  * this is a workaround for https://github.com/apache/arrow/issues/54885
  * requires `banff >= 3.2.2`, as the function comes from `_common` subpackage
  * use `banff.options.join_backend='duckdb'` to use duckdb backend package-wide for banff and banffprocess
* Removed the max character limit on both `leftside` and `rightside` fields of the Edits metadata schema
* Datasets with character data will now use `large_string` instead of `string` to enable use of larger datasets that would otherwise overflow their memory capacity set by the `string` type
* Fix bug causing categorical or dictionary columns in input data files to lose their dtype after applying a process control via duckdb
* Fix bug causing incorrect output files to be given for certain Algorithms when calling Estimator in a job

## 2026-July-16 (Version `2.1.0`)

* Remove upper limit on pyarrow version
* Drop support for pyarrow 9.1.*
* Add testing of Python 3.14
* Improve plugin loading to better report issues with plugin directory and print debug messages to report progress
* Replace deprecated DuckDB method `.fetch_arrow_table()` with backwards compatible `.to_arrow_table()`
* Minimum Pandas version increased to 2.2.0
* Improved metadata error reporting during validation
* Improved normalization of inputs during metadata initialization to properly strip fields containing only whitespace
* `save_format` may now be given as ".parquet" (instead of ".parq") and it will be used instead of the short form when saving outputs
* DuckDB dependency updated to allow 1.4.0 and above or 1.3.0 and below
* Fixes an issue causing process controls to crash with an `AttributeError`, related to DuckDB version 1.4.0 and above
* Outlier: method parameter
  * Deprecates the 'CURRENT', 'HISTORIC' and 'RATIO' methods. These have been replaced by the 'HB' (HIDIROGLOU-BERTHELOT) method.
  * 'SIGMAGAP' has been renamed to just 'SG', only the short form is permitted in Outlierspecs metadata
* The Auxiliary data file is no longer supported.
* Added support for Apache Arrow IPC and Feather as output formats
* Dropped support for Python 3.10
* 'Edits' metadata now allows an unlimited number of edit elements
* New parameters added to Outlier proc and metadata table: `lowerp` and `upperp`
  * Adds support for new feature in Banff's Outlier proc: adjustable percentiles when calculating Q1 and Q3
* The location of your input JSON file can now be provided as a path relative to your CWD or as a fully qualified filepath

## 2025-June-2 (Version `2.0.3`)

* Various documentation updates for public github release

## 2025-March-07 (Version `2.0.2`)

* Fixed bug where every proc in a jobs file was expected to exist, rather than just the procs which are called in the active job sequence
* New input parameters added
    * `indata_hist_filename`, `indata_aux_filename` and `instatus_hist_filename`
    * Intended to replace the previous `histdata_filename`, `auxdata_filename` and `histstatus_filename` though one or the other may be used until they are fully deprecated
* Fixed bug disallowing process controls using the same controlid, parameter and targetfile but different values
* Clarification regarding the use of on-disk tables in value fields of process controls has been added to the Processor User Guide

## 2025-January-24 (Version `2.0.1`)

* Documentation:
    * Various minor updates
    * French version of metadata-tables.md has been added
* Dependencies: 
    * Duckdb and Pyarrow versions are now bound below 2 and 19, respectively, as a result of compatibility issues with pyarrow version 19 and the available versions of pandas and duckdb

## 2025-January-13 (Version `2.0.0`)

The initial production release of the Python version of the Banff Processor.
* Compatible with banff v3.1
* For a detailed description of new features and differences between the SAS based version, please see our [migration guide](./migrating-from-sas-python.md)