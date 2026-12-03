The MOD10A1 gridded product specification reports a nominal spatial resolution of 500m(463.31m technically). The MODIS sensor has at nadir spatial resolution of 500m for band 3-7 (https://modis.gsfc.nasa.gov/about/specifications.php) of which band 4 (visible green) and band 6 (shortwave near-infrared) is used to compute the NDSI value.

Since MODIS collects data by whiskbroom mechanism there is an increase of ground pixel size corresponding to the detector pixel (image pixel) as we move toward the edges of the swath. This increase means we are losing the spatial resolution at the edges since the signal acquired in an image pixel is an aggregated response from a much larger area.

(upto 4\* 6 times larger: [https://mcst.gsfc.nasa.gov/forums/images-seem-distorted-edges-scans-why-and-what-can-be-done?utm_source=chatgpt.com](https://mcst.gsfc.nasa.gov/forums/images-seem-distorted-edges-scans-why-and-what-can-be-done?utm_source=chatgpt.com))

In the forum reprojection is suggested but doesn’t our gridded product(500m) gets populated with a very coarse resolution product (significantly more than 500 at edges).

(Also, Here probably GCP’s not required coz the MODIS product is already geolocated and just resampling is done. Creating a sinusoidal grid and for the new pixels in this grid finding the location of  pixels in the bowtied product and then choosing what to populate our pixel with(nearest neighbor/various interpolation))

---
#### Unresolved question:

So isn’t using a 500m (higher resolution) gridded product obtained from a lower resolution scanning problematic during quantitative analysis? Since this creates a false sense of availability of higher resolution information than what we actually took from the satellite, just like chopping up a 200\*200 pixeled image into 1000\*1000 pixeled image doesn’t necessarily mean a higher resolution even though some kind of resampling is probably done . Is reporting across-track distribution of error reported after use of these dataset common maybe?

---
#### Is the error caused by this not that significant?

Found a paper that is related to this. [https://ieeexplore.ieee.org/document/6714568](https://ieeexplore.ieee.org/document/6714568)
Currently beyond my understanding though with the point spread stuff though.

[https://amt.copernicus.org/articles/8/5277/2015/](https://amt.copernicus.org/articles/8/5277/2015/) (Look later)


---

#### While selecting the data for the pixel value, at-nadir values does get preferred though.

“Once the data have been gridded, the selection algorithm identifies the best observation from the one to several MOD10_L2 C6.1 swaths mapped into each grid cell. The criteria used to select these swaths include: which observations were acquired nearest local solar noon, which were nearest the orbit nadir, and which offer the greatest coverage in the cell”

Here,

1.At local solar noon - sun vertically above so terrain shadow less
2.At nadir - high resolution (also probably only valid for polar regions where the Terra satellite passes multiple times a day and not valid for the equatorial regions where only one daily coverage is obtained [MOD10A is a daily product])
Greatest coverage – ?? partial coverage vayeko cell ma ni pixel value assign garnu thik ho ta ani, doesn’t make sense tbh.Or means smt else.Not sure.
