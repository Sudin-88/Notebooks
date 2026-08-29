import numpy as np
import rasterio


# 1.  QA Files
qa_pixel_path = r"D:\Backup\Downloads\Courses\Applied RS\Comparision of 6s and DOB with\Bulk download\LC09_L1TP_141041_20260810_20260810_02_T1_QA_PIXEL.TIF"
qa_radsat_path = r"D:\Backup\Downloads\Courses\Applied RS\Comparision of 6s and DOB with\Bulk download\LC09_L1TP_141041_20260810_20260810_02_T1_QA_RADSAT.TIF"

# 2. Extract Cloud Mask from QA_PIXEL (Bit 3: Cloud)
with rasterio.open(qa_pixel_path) as src:
    qa_pixel = src.read(1)
    # Bitwise check for Bit 3 (Cloud flag)
    cloud_mask = ((qa_pixel >> 3) & 1) == 1
    total_clouds = np.sum(cloud_mask)

# 3. Read Radiometric Saturation Mask from QA_RADSAT
with rasterio.open(qa_radsat_path) as src:
    qa_radsat = src.read(1)

# Mapping of QA_RADSAT bit positions to Landsat bands
band_bit_mapping = {
    "Band 1 (Coastal)": 0,
    "Band 2 (Blue)": 1,
    "Band 3 (Green)": 2,
    "Band 4 (Red)": 3,
    "Band 5 (NIR)": 4,
    "Band 6 (SWIR 1)": 5,
    "Band 7 (SWIR 2)": 6,
}

# Print Header
print(
    f"{'Band Name':<22} | {'Cloud Pixels':<16} | {'Saturated Pixels':<18} | {'Overlap Pixels':<16}"
)
print("-" * 80)

# 4. Compute pixel counts per band 
for band_name, bit_pos in band_bit_mapping.items():
    # Bitwise check for band saturation bit position
    band_saturated_mask = ((qa_radsat >> bit_pos) & 1) == 1
    sat_count = np.sum(band_saturated_mask)

    # Boolean AND to isolate overlapping pixels
    overlap_mask = cloud_mask & band_saturated_mask
    overlap_count = np.sum(overlap_mask)

    print(
        f"{band_name:<22} | {total_clouds:<16,} | {sat_count:<18,} | {overlap_count:<16,}"
    )