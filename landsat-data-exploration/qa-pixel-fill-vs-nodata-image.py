import numpy as np
import rasterio

# Simple file paths
b4_file = r"D:\Backup\Downloads\Courses\Applied RS\Comparision of 6s and DOB with\Bulk download\LC09_L1TP_141041_20260810_20260810_02_T1_B4.TIF"
qa_file = r"D:\Backup\Downloads\Courses\Applied RS\Comparision of 6s and DOB with\Bulk download\LC09_L1TP_141041_20260810_20260810_02_T1_QA_PIXEL.TIF"

# 1. Process Band 4
with rasterio.open(b4_file) as src_b4:
    b4_data = src_b4.read(1)
    b4_shape = b4_data.shape
    b4_total_pixels = b4_data.size
    nodata_val = src_b4.nodata

    # Count NoData pixels based on metadata Nodata value
    b4_nodata_count = (
        np.sum(b4_data == nodata_val)
    )

# 2. Process QA_PIXEL
with rasterio.open(qa_file) as src_qa:
    qa_data = src_qa.read(1)
    qa_shape = qa_data.shape
    qa_total_pixels = qa_data.size

    # Bit 0 is Fill (Bitwise AND with 1 checks if Bit 0 is set to 1)
    fill_count = np.sum((qa_data & 1) == 1)

# 3. Output results
print(f"--- Band 4 Metadata ---")
print(f"Shape: {b4_shape}")
print(f"Total Pixels: {b4_total_pixels:,}")
print(f"NoData Pixels: {b4_nodata_count:,}\n")

print(f"--- QA_PIXEL Metadata ---")
print(f"Shape: {qa_shape}")
print(f"Total Pixels: {qa_total_pixels:,}")
print(f"Fill Pixels (Bit 0): {fill_count:,}\n")

diff = b4_nodata_count - fill_count
print(f"Difference (Band 4 NoData - QA Fill): {diff:,}")