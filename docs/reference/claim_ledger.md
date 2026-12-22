# Quantitative evidence

The [claim ledger](../../data/claim_ledger.yaml) records a source for each
claim and an `artifact_path` for its evidence anchor. The page count points
to the generated render report, and the trim dimensions point to the
specimen PDF. The figure count points to
[the generator](https://github.com/docxology/template_newspaper/blob/6d6e97d92443a0123a0d797b6993120b27407972/src/newspaper/figures.py#L507-L518),
which is source code. The [figure test](../../tests/test_figures.py) runs
that generator and checks the number of outputs against the ledger.

The [archived August 2 test report](https://github.com/docxology/template_newspaper/blob/288a465597fbcf4cb7ad02e6a836edcb917a5ed9/output/reports/test_results.md)
records 150 passing project tests and 99.23% coverage for that snapshot.
The ledger's August 14 coverage entry is a separate reported run. Use the
[current test command](../quickstart.md#run-the-native-checks) to measure
branch-inclusive coverage for a new checkout, and retain the revision and
command with its result.

The ledger's 1879 value applies to the *Del Norte Record* predecessor.
The [regional newspaper history](https://www.humboldt.edu/special-collections/northwestern-california-newspapers-del-norte-region)
dates the formation of the *Del Norte Triplicate* title to 1912.
