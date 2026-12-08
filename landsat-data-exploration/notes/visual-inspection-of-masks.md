### Water pixels:<br>
Quite a lot of river pixels have been classified as cloud by the cloud mask( high confidence cloud + dilated clouds + cirrus). This might be due to the high sediment concentration in those rivers. 
Additionally, while the water mask does seem to capture scattered ponds in farmlands quite well it is however quite insufficient in distinguishing water in rivers.

<p align="center">
  <img src="../images/visual-inspection-of-masks/water/Screenshot%20(2434).png" width="48%" />
  <img src="../images/visual-inspection-of-masks/water/Screenshot (2435).png" width="48%" />
</p>

### Snow pixels:<br>
1. Incomplete detection of snow covered areas:<br>
A lot of snow covered pixels weren't flagged as such by the snow mask (bit 5 - high confidence snow cover). Bit 12 and 13 could be used to set up less stringent classification condition for snow that might increase the number of pixels flagged as snow.

<p align="center">
  <img src="../images/visual-inspection-of-masks/snow/Screenshot (2455).png" width="48%" />
  <img src="../images/visual-inspection-of-masks/snow/Screenshot (2456).png" width="48%" />
</p>

2. Overlap with the cloud mask:<br>
Multiple pixels are flagged as both cloud and snow.


<p align="center">
  <img src="../images/visual-inspection-of-masks/snow/Screenshot (2457).png" width="48%" />
  <img src="../images/visual-inspection-of-masks/snow/Screenshot (2458).png" width="48%" />
</p>


Note that:<br>
Further analysis of the rasters created using the individual component of the used cloud mask (high confidence cloud, dilated cloud, cirrus)  would reveal the exact source of the misclassification of river pixels. This would also reveal the source of error which caused the overlap in the case of snow pixels.
