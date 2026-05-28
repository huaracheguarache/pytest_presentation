import xarray as xr


def get_last_value(index, area):
    index_path = {'sia': 'ice_area', 'sie': 'ice_extent'}

    ds = xr.open_dataset(
        'https://thredds.met.no/thredds/dodsC/osisaf/met.no/ice/index/'
        f'sii_v3p0/nh/{index_path[index]}_{area}_sii-v3p0_daily.nc'
    )

    return ds[index].values[-1]
