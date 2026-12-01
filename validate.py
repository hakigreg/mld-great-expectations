"""Validate a local order batch with Great Expectations Core."""
import argparse
import json
from pathlib import Path

import great_expectations as gx
import pandas as pd

ROOT = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data', type=Path, default=ROOT / 'data/orders.csv')
    parser.add_argument('--output', type=Path, default=ROOT / 'artifacts/validation.json')
    args = parser.parse_args()
    frame = pd.read_csv(args.data)

    # Rebuild metadata each run so this Lab needs no GX server or persistent store.
    context = gx.get_context(mode='ephemeral')
    context.enable_analytics(False)
    context.variables.progress_bars = {'globally': False}
    source = context.data_sources.add_pandas(name='local_pandas')
    asset = source.add_dataframe_asset(name='orders')
    batch = asset.add_batch_definition_whole_dataframe('all_orders')
    suite = context.suites.add(gx.ExpectationSuite(name='order_contract'))
    for expectation in [
        gx.expectations.ExpectTableRowCountToBeBetween(min_value=1),
        gx.expectations.ExpectColumnValuesToNotBeNull(column='order_id'),
        gx.expectations.ExpectColumnValuesToBeUnique(column='order_id'),
        # A range check alone does not express completeness: check nulls separately.
        gx.expectations.ExpectColumnValuesToNotBeNull(column='amount'),
        gx.expectations.ExpectColumnValuesToBeBetween(column='amount', min_value=0.01),
        gx.expectations.ExpectColumnValuesToBeInSet(column='status', value_set=['paid', 'pending']),
    ]:
        suite.add_expectation(expectation)
    validation = context.validation_definitions.add(
        gx.ValidationDefinition(name='validate_orders', data=batch, suite=suite)
    )
    result = validation.run(batch_parameters={'dataframe': frame})
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result.to_json_dict(), indent=2) + '\n')
    for item in result.results:
        config = item.expectation_config
        print(f"{'PASS' if item.success else 'FAIL'} {config.type} "
              f"{config.kwargs.get('column', '(table)')}")
    stats = result.statistics
    print(f"{'PASS' if result.success else 'FAIL'}: "
          f"{stats['successful_expectations']}/{stats['evaluated_expectations']} expectations; "
          f"{len(frame)} rows")
    print(f'Result: {args.output}')
    return 0 if result.success else 1


if __name__ == '__main__':
    raise SystemExit(main())
