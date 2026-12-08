
**Jump to:**<br>[Foundational stuff](#foundational-stuff)<br>[Changes in GIFOV due to changes in Earth's terrain](#changes-in-gifov-due-to-changes-in-earths-terrain)<br>[Spatial Sampling](#spatial-sampling)<br>[Bowtie effect](#bowtie-effect)<br>[Quick links](#quick-links)<br>[SR retrieval Project Relevant](#sr-retrieval-project-relevant)

---

### Foundational stuff:<br>
The following series of texts is a digital compilation of my notes trying to answer some questions that i had in mind while studying the basics of remote sensing.

1.All the materials that I referred say "The sensor measures radiance" .But does it? The radiance is this quite involved quantity involving projected area and solid angle and it's quite difficult to imagine a sensor capturing the changes to all that stuff . Thinking about this physically does kind of makes sense, however a precise derivation will seal the deal.

1.1 [Relationship between Scene Radiance and Image Irradiance](./notes/Relationship%20between%20Scene%20Radiance%20and%20Image%20Irradiance.md)<br>1.2 [Radiance and EO satellites](./notes/2_Radiance%20and%20EO%20satellites.md)<br>1.3 [Probable derivation of the Linear Relationship between DN and L](./notes/2_Probable%20derivation%20of%20the%20Linear%20Relationship%20between%20DN%20and%20L.md)

The proportionality between $d\phi_i$ received at the image plane/detector and $L$ emitted by the scene does make it easier to accept that "The sensor measures radiance".<br><br>2.[Area of dAs that we perceive](./notes/2_Area%20of%20da_s%20that%20we%20perceive.md)<br><br>3.The radiance is defined using the projected area and it's unsettling. Why do we need the $\cos\theta$ term? The videos/books say it's because "We see the projected area". But why care about the area that we see and not  just use $dA$, the actual area.<br>I define a quantify without this term and call it the "Directional emission" and then show that the $\cos\theta$ actually is an inevitable term if we are going to define a quantity that quantifies "Directional perception of brightness". The "perception" matters because it's what we see/what the sensor measures.

3.1 ["Directional_Emission"](./notes/__Directional_Emission__.md)<br>3.2 [cos term in Radiance and "Perceived_Brightness"](./notes/cos%20term%20in%20Radiance%20and%20__perceived_brightness__.md)<br>3.3 [Lambertian surface and Brightness Perception_(Scanned)](./images/lambertian-surface-brightness-perception.jpg)

---

### Changes in GIFOV due to changes in Earth's terrain:<br>
1.[Change in GIFOV due to Altitude](./notes/2_Change%20in%20GIFOV%20due%20to%20altitude.md)<br>2.[Change in GIFOV due to Terrain Slope and Aspect](./notes/Change%20in%20GIFOV%20due%20to%20Terrain%20Slope%20and%20Aspect.md)<br>3.Change in GIFOV due to consideration of  spherical surface(Try it out later)

---

### Spatial sampling:<br>
[Notes on Spatial sampling done by MODIS](./notes/Spatial%20Sampling%20done%20by%20MODIS.md)<br>Based on:<br>[Cropped_MODIS Level 1A Earth Location_ATBD_Version 3.0](./documents/annotated_atbd_mod28_v3.pdf)

---

### Bowtie effect:<br>
[Some unresolved thoughts on Bowtie Effect and it's influence on Interpretation of L3 Gridded Products](notes/Some%20unresolved%20thoughts%20on%20Bowtie%20Effect%20and%20it's%20influence%20on%20Interpretation%20of%20L3%20Gridded%20Products.md)

#### VIIRS and bowtie effect:<br>
1.Unlike MODIS, VIIRS performs aggregation across track to create more horizontally uniform pixels and deletion to reduce data redundancy during transmission.<br>[Section_2_Aggregation_and_deletion](./documents/viirs%20annotated%20Extract[3-5].pdf)<br>Adopted from:<br>[Gladkova et al. (2016) – Improved VIIRS and MODIS SST Imagery]( https://www.mdpi.com/2072-4292/8/1/79)<br><br>2.[0.24km pixel aggregation](./documents/NOAA-NESDIS-Extract[36].pdf)<br>3.[Interactive Visualization of Bowtie effect | Aggregation | Deletion | VIIRS ](https://oceancolor.gsfc.nasa.gov/resources/docs/bowtie/viirs/) (Noice)<br>Notice that one grid unit has exactly one color. No resampling to new grid on master map seems to have been done. This is probably created by reprojecting only the footprint corners to the master map and then creating a grid and then filling the DN values in corresponding footprints.

---

### Quick links:

#### Image Pre-Processing:

Geometric transformation:<br>[Cropped_Kang-tsung Chang](./documents/Cropped_Kang-tsung%20Chang.pdf)<br>[Geometric Distortions in Recorded Images | Part 7](https://www.youtube.com/watch?v=USkIJmwKS8U&list=PLgxX4AQ_KUQ-3x7Qr4aEwtMvRnqSFeVI-&index=9)<br>[Correcting Geometric Distortion in the Image | Part 8](https://www.youtube.com/watch?v=iyIHdmn_Zq4&list=PLgxX4AQ_KUQ-3x7Qr4aEwtMvRnqSFeVI-&index=8)<br>[Correcting Geometric Distortion using Mapping Functions and Control Points | Lecture | Part – 9](https://www.youtube.com/watch?v=cwv65GVZdZI&list=PLgxX4AQ_KUQ-3x7Qr4aEwtMvRnqSFeVI-&index=9)<br>[Resampling Techniques | Part 10](https://www.youtube.com/watch?v=uJUkpcOT3SQ&list=PLgxX4AQ_KUQ-3x7Qr4aEwtMvRnqSFeVI-&index=10)<br>[Image to Image Registration Using Control Points | Part – 11](https://www.youtube.com/watch?v=kEy20apXNvI&list=PLgxX4AQ_KUQ-3x7Qr4aEwtMvRnqSFeVI-&index=11)<br>(Notice that higher order polynomials doesn't necessarily give higher accuracy. Lower order generalizes well for regions beyond the coverage of the control points in this case.)

[Image preprocessing techniques | ISRO ](https://www.youtube.com/watch?v=BZxstS0NL4A)

#### Misc: 
[Radiometry_pedrotti](./documents/Radiometry_pedrotti-introduction-to-optics-3rd.pdf)<br>[Working with spectral indices(Prof Eswar)](./notes/Working%20with%20spectral%20indices(Prof%20Eswar).md) <br>[First Principles of Computer Vision](https://fpcv.cs.columbia.edu/)<br>[NPTEL](https://nptel.ac.in/courses/105101206)<br>Remaining: Week 7 (Thermal RS), W8 (Passive Microwave), W9 (Active Microwave), W10(Platforms) \[L35-L55]

---

### SR retrieval Project Relevant:
[Theoritical derivation of atmospheric correction coeffiecients xa,xb,xc consistent with 6S](./notes/atmospheric-correction-derivation-note.md)

