Landsat 9 scene "LC09\_L1TP\_141041\_20260810\_20260810\_02\_T1" was used.

<br>

<br>





1\\. Pixels flagged by QA\\\_PIXEL as fill values don't exactly match with the nodata pixels in the individual images:

https://forum.earthdata.nasa.gov/viewtopic.php?t=8146



Code:\&nbsp;\&nbsp;qa-pixel-fill-vs-nodata-image.py

<br>

<br>



2\\. The data user handbook mentions that saturation for OLI-2 is quite rare. Inspection is done to see number of pixels saturated in all the bands and how many of those are saturated due to the clouds.



|Band Name              | Cloud Pixels     | Saturated Pixels   | Overlap Pixels|

|-----------------------|------------------|--------------------|--------------|

|Band 1 (Coastal)       | 31,083,333       | 17                 | 0|

|Band 2 (Blue)          | 31,083,333       | 67                 | 1|

|Band 3 (Green)         | 31,083,333       | 35                 | 0|

|Band 4 (Red)           | 31,083,333       | 40                 | 1|

|Band 5 (NIR)           | 31,083,333       | 216                | 212|

|Band 6 (SWIR 1)        | 31,083,333       | 41                 | 0|

|Band 7 (SWIR 2)        | 31,083,333       | 56                 | 0|



no saturation flags given for thermal though probably coz they don't saturate except during fire.  

cloud saturation is quite rare in all the bands except NIR! wonder why.  

seems like the locations that caused saturation in other bands absorbs in NIR. a water body?  

Later: check the locations that caused the detector saturation.  



Code: cloud-saturation-overlap.py

<br>

<br>



3\\. Let's inspect the number of pixels hitting the max DN count on the image vs the pixels that was flagged by QA\\\_RADSAT.







|Band Name | DN == 65535 Count  | QA Saturated Count | Overlap Count|

|-----------------------------|---------------------|--------------------|-------|

|B1 | 17                 | 17                 | 17|

|B2 | 67                 | 67                 | 67|

|B3 | 35                 | 35                 | 35|

|B4 | 40                 | 40                 | 40|

|B5 | 216                | 216                | 216|

|B6 | 12                 | 41                 | 12|

|B7 | 17                 | 56                 | 17|



The only discrepancy is in the SWIR bands. Pixels flagged as saturated by QA\\\_RADSAT is significantly more than those hitting the max DN. wonder why!!  

The pixels getting flagged as saturated but not hitting the max DN count is probably due to resampling effects but why only on SWIR region for this scene?  



code: sanity check remaining





