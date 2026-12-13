### Notes from studying and testing Landsat products

---
[LSDS-2082](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/s3fs-public/media/files/LSDS-2082_L9-Data-Users-Handbook_v1.pdf)   
Landsat 9 scene "LC09\_L1TP\_141041\_20260810\_20260810\_02\_T1" was used.

---

<br>

1\. Pixels flagged by QA_PIXEL as fill values don't exactly match with the nodata pixels in the individual images:  
https://forum.earthdata.nasa.gov/viewtopic.php?t=8146  
Code:&nbsp;&nbsp;qa-pixel-fill-vs-nodata-image.py<br>

Update:<br>
EROS replied as:<br>
"What you are seeing is the difference in coverage between the OLI Sensor and the TIRS sensor. The QA band will cover the full extent of the OLI sensor, the TIRS sensors are slightly smaller which is why you are seeing the different edge. <br>
Luckily the sidelap (overlap between two adjacent scenes) should cover these areas."<br>
(Exact coverage of the sensor seems to be present in [this paper](https://www.mdpi.com/2072-4292/15/14/3524). See if the number of mismatch pixels is explained by the coverage given here some day.)

2\. The data user handbook mentions that saturation for OLI-2 is quite rare. Inspection is done to see number of pixels saturated in all the bands and how many of those are saturated due to the clouds.

|Band Name              | Cloud Pixels     | Saturated Pixels   | Overlap Pixels|
|-----------------------|------------------|--------------------|--------------|
|Band 1 (Coastal)       | 31,083,333       | 17                 | 0|
|Band 2 (Blue)          | 31,083,333       | 67                 | 1|
|Band 3 (Green)         | 31,083,333       | 35                 | 0|
|Band 4 (Red)           | 31,083,333       | 40                 | 1|
|Band 5 (NIR)           | 31,083,333       | 216                | 212|
|Band 6 (SWIR 1)        | 31,083,333       | 41                 | 0|
|Band 7 (SWIR 2)        | 31,083,333       | 56                 | 0|



-no saturation flags given in QA_RADSAT for thermal though, probably coz they only saturate on excpetional cases?<br>
From data user handbook:<br>"While the TIRS-2 sensor is not usually affected by radiometric
saturation, however volcanos and fires can saturate the sensor. "
<br>
-cloud saturation is quite rare in all the bands except NIR. wonder why??<br>
-also it's not necessary that the clouds caused the saturation even though a pixel might be flagged as both cloud and saturated?<br>
-Later: check the locations that caused the detector saturation. maybe this will answer this question<br>
Code: cloud-saturation-overlap.py<br>

3\. Let's inspect the number of pixels hitting the max DN count on the image vs the pixels that was flagged by QA_RADSAT.

|Band Name | DN == 65535 Count  | QA Saturated Count | Overlap Count|
|------------------------|---------------------|------|-------|
|B1 | 17                 | 17                 | 17|
|B2 | 67                 | 67                 | 67|
|B3 | 35                 | 35                 | 35|
|B4 | 40                 | 40                 | 40|
|B5 | 216                | 216                | 216|
|B6 | 12                 | 41                 | 12|
|B7 | 17                 | 56                 | 17|



The only discrepancy is in the SWIR bands. Pixels flagged as saturated by QA_RADSAT is significantly more than those hitting the max DN. wonder why?  
The pixels getting flagged as saturated but not hitting the max DN count is probably due to resampling effects? The pixels affected by saturation probably have pixels with low DN nearby and they bring down the pixel value during resampling.  Are there any other explanation too? Check it out later.<br>
why only on SWIR region for this scene though?  
Code: sanity check remaining

<br>

4\. Unresolved:  
Landsat 8 and Landsat 9 data are delivered in 16-bit unsigned integer format while their radiomtric resolutions are 12 bit and 14 bit.  
"The 12-bit data are scaled to 16-bit integers and delivered in the Level-1 data products. Products are scaled to 55,000 grey levels"  
4096 and 16384 to 55,000 ???   
Investigate later.  
https://www.usgs.gov/landsat-missions/landsat-8

### SR retrieval project:

1\. Terrain occlusion: [Folder (draft)](https://github.com/Sudin-88/Notebooks/tree/main/landsat-data-exploration/terrain-occlusion) <br>
2\. [Visual inspection of water and snow mask](notes/visual-inspection-of-masks.md)<br>
3\. [Cloud shadow (reddit)](https://www.reddit.com/r/gis/comments/vtp6jx/data_problems_in_landsat_qa_band/
)<br>
4\. [Reminder - Caveats and Constraints -Landsat 8-9 science guide](docs/from-science-guide-Caveats-and-Constraints.pdf)

