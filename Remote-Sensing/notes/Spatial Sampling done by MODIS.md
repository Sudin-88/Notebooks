#### A few things before the main one:
If we are talking about the band 1,2 the sample time is 83.333 $\mu sec$ and the detector footprint is 250m.

Distance travelled by earth(rotation) in this time = 465 m/s $*$ 73.333 $\mu sec$ = 3.87 $cm$
Distance travelled by Terra in this time = 7.5 $km/s$ $*$ 73.333 $\mu sec$ = 62 $cm$

These distances are negligible compared to the detector footprint of 250m.
So we can essentially consider the earth-satellite system as  stationary during  the sampling time and  assume the satellite is at the same location above the earth and the mirror is rotating from this stationary position during one sampling.

Now, $H=705 \,km$
MODIS mirror scan rate =203 $rev/min$ = $20.3*2\pi\,\,rad/60 sec$
$\theta = arc/r \implies arc=(2\theta)H=(2\omega\Delta t_{sampling\,time})=249.77m$ 
The  factor of 2 in the $\theta$ is due to the fact that rotation of the mirror causes rotation of the reflected ray to double.

This is consistent with what is written on the document:
>This sampling interval is typically the amount of time it takes the projected image of the detector on the ground to move sideways (along-scan) one sample.


<p align="center">  <img src="../images/spatial-sampling-done-by-modis/Fig_1.jpg" width="256" alt="Fig_1"></p>
*Reminder: Principle of reversibility applies. The derivation is usually shown for a fixed incident ray and the change in direction of the reflected ray. Here the reflected ray is fixed and the incident rays are rotated.*

Also, Keep in mind that sampling time = integration time (73.333 $\mu sec$) + detector readout (10 $\mu sec$) . Here detector readout time is ignored.

#### Some stuff on triangular response:
The consequence of the triangular response is that the area of the earth near the center of the nominal  pixel contributes more to the signal for that pixel than the area near the edges of that pixel.


 Why?
 Look fig 2-4, imagine a sliding square starting at the "Detector at the start of sample" and over the sampling time sliding over to the right and at the end it reaches at "Detector at the end of sample"
 The center of nominal pixel i.e. the i.e. the common edge of "Detector at the start of sample" and "Detector at the end of sample" will be contributing to the signal of the detector throughout the sampling time whereas the edges will be contributing for significantly less time. It's nice if we could show that the varying dwell time on various areas results in this triangular form.(Leave this for now)
 
<p align="center">  <img src="../images/spatial-sampling-done-by-modis/Fig_2.png" width="476" alt="Fig_2"></p>
 
 Note that the pixel values will contain info of adjacent pixels. Look at the fig: 2-5, Pixel P2 will contains signal also contained in P1 and P2. Hence the adjacent pixel values are correlated to each other.
 
<p align="center">  <img src="../images/spatial-sampling-done-by-modis/Fig_3.png" width="476" alt="Fig_3"></p>

Doesn't the correlation affect our data though? We say pixel P2 contains signal for some certain location represented by P2 and use it but it contains signal from adjacent locations P1 and P2 too. The signals are low from these adjacent location though, as seen from the triangular response so probably doesn't matter much. Even if the signals weren't that low it wouldn't be that big of a problem ? Since the earth's features are continuous for great area and not discrete, as in we don't see 250m patch of grass then 250m patch of snow then 250m patch of water all very near to each other. So the mixing of signals don't matter much since the earth is spatially highly correlated to a great extent ?

Also note that "weighing function" isn't really explicitly defined anywhere in this document. Maybe it's introduced during advanced RS courses. Here I think of it like a probability density function. The area covered by the triangle and the the del x represent the percent of signal response recorded that was contributed by that del x.
Seems reasonable based on what's given on the document though. Look fig 2-6 too.

##### Some unrelated calcs:
Tried reading the arrangement and assembly of the instrument, goes over the head very quickly. Not sure if one should use this simple geometry for the complicated system they describe. Math checks out though.
<p align="center">  
<img src="../images/spatial-sampling-done-by-modis/Fig_4.png" width="376" alt="Fig_4">
<img src="../images/spatial-sampling-done-by-modis/Fig_5.png" width="366" alt="Fig_5">
</p>
$tan\theta = (detector\,\,dimension/2)/focal\,\,length$
$tan\theta = (135 \mu m/2)/(380.859mm) = 1.7723*10^{-4}$ 
$tan \theta = (ground\,\,footprint/2)/height\,\,above\,\,ground$
$ground\,\,footprint=2\tan\theta*height\,\,above\,\,ground$
$height\,\,above\,\,ground=705\,km$
$\implies  ground\,\,footprint=250\,m$

Let's try out these things out for a push broom sensor:
(Note that none of the stuff below is verified and the values are taken just from a quick google search so take it with a grain of salt.)

OLI sensor:
No readout time?????
**For 30m bands:**
distance between position of sensor footprint at start of integration time and end of integration time:
$d=v*\Delta t_{int} = 7.5km/s * 3.6 ms = 27m$ 

**For 15m bands:**
distance between position of sensor footprint at start of integration time and end of integration time:
$d=v*\Delta t_{int} = 7.5km/s * 1.8 ms = 13.5m$ 

Both are similar to their ground footprints.

[MODIS-Integration-Readout-Sampling-Time](../documents/integration-readout-sampling-time.pdf)