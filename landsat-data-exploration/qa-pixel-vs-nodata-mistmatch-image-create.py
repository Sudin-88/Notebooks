import numpy as np
import rasterio

# Simple file paths
b4_file = r"D:\Backup\Downloads\Courses\Applied RS\Comparision of 6s and DOB with\Bulk download\LC09_L1TP_141041_20260810_20260810_02_T1_B4.TIF"
qa_file = r"D:\Backup\Downloads\Courses\Applied RS\Comparision of 6s and DOB with\Bulk download\LC09_L1TP_141041_20260810_20260810_02_T1_QA_PIXEL.TIF"
output_file = r"D:\Backup\Downloads\Courses\Applied RS\Comparision of 6s and DOB with\Bulk download\qa-fill-vs-nodata-mismatch.tif"

with rasterio.open(b4_file) as src_b4, rasterio.open(qa_file) as src_qa:
    b4_data = src_b4.read(1)
    qa_data = src_qa.read(1)
    nodata_val = src_b4.nodata

    # 1. Identify conditions for each band
    is_b4_nodata = (b4_data == nodata_val)
    is_qa_fill = (qa_data & 1) == 1

    # 2. Find mismatch (where one is True and the other is False)
    mismatch_mask = is_b4_nodata ^ is_qa_fill

    # 3. Create output array (1 for mismatch, 0 for matching pixels)
    out_data = np.zeros(b4_data.shape, dtype=np.uint8)
    out_data[mismatch_mask] = 1

    # 4. Save to GeoTIFF using Band 4's spatial metadata
    profile = src_b4.profile.copy()
    profile.update(
        dtype=rasterio.uint8,
        count=1,
        nodata=0,  # Sets 0 as NoData so matching pixels are transparent in QGIS
    )

    with rasterio.open(output_file, "w", **profile) as dst:
        dst.write(out_data, 1)

print(
    f"Saved mismatch raster as '{output_file}'. Total mismatch pixels: {np.sum(mismatch_mask):,}"
)