import unittest.mock as mock

import numpy as np
import xarray as xr
from fetch_index import get_last_value


@mock.patch('fetch_index.xr.open_dataset')
def test_get_last_value(mock_open_dataset):
    time = np.arange('2026-01-01', '2026-01-03', dtype='datetime64[D]')
    sie = [10, 11]
    mocked_ds = xr.Dataset(
        data_vars=dict(time=(['time'], time), sie=(['time'], sie))
    )

    mock_open_dataset.return_value = mocked_ds

    assert get_last_value('sie', 'nh') == 11
