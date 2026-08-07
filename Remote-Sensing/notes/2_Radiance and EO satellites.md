\# In case of EO satellites

#### Center detector pixel:
<p align="center">  <img src="../images/radiance-and-eo-sat/Fig_1.jpg" width="596" alt="Fig_1"></p>
$$
E=L(\pi/4)\left(\frac{d}{f}\right)^2\cos^4\alpha
$$
$$
d\phi_i/dA_i=L(\pi/4)\left(\frac{d}{f}\right)^2\cos^4\alpha
$$
$$
d\phi_i=L(\pi/4)\left(\frac{d}{f}\right)^2\cos^4\alpha \,dA_i
$$Here, 
$\alpha=0$ $\implies$ $\cos \alpha$=1
$dA_i$ , the detector pixel size doesn't change.
d/f , is the property of the optical system. This remains constant too.

So,
$$
d\phi_i\propto L
$$
i.e. the power received at the image plane/detector is proportional to the scene radiance 

#### Off-center detector pixel:
<p align="center">  <img src="../images/radiance-and-eo-sat/Fig_2.jpg" width="636" alt="Fig_2"></p>
 $$
d\phi_i\propto L\cos^4\alpha
$$
Due to  this $\cos^4\alpha$ term the power received by the sensor is different for the center pixel vs off-center pixel even though they get the same radiance L. Hence the sensor response to same L is different.
I suppose a correction on $\cos ^4\alpha$ on off-center pixels can be done knowing the viewing geometry to get the same $d\phi$ for same L  and hence maintain the proportionality:  $d\phi_i \propto L$. I guess calibration of the sensor before launching them achieves this.

(Note that as we go away from the center  $\alpha \uparrow \implies \cos\alpha \downarrow \implies d\phi \downarrow$ . i.e.  There is a darkening of images toward the borders. This effect is called natural vignetting.)



#### Whiskbroom:
I tried to analyze this for a whiskbroom but the fact that the mirror rotates instead of the entire lens and detector makes things complicated. 

Is the radiance directed to the lens by a point in the mirror same as the corresponding radiance directed from the corresponding ground point to the mirror assuming no energy absorption by mirror?
Thus measuring the radiance from the mirror is equivalent to measuring radiance from the ground point?
I don't know.
Is fig 2 equivalent as fig 1 in terms of radiance received/image irradiance??
Can't really answer these with my current knowledge of optics. So leave them for now.


 <p align="center">  
<img src="../images/radiance-and-eo-sat/Fig_4.jpg" width="376" alt="Fig_3">
<img src="../images/radiance-and-eo-sat/Fig_5.jpg" width="316" alt="Fig_4">
</p>
 
<p align="center">  <img src="../images/radiance-and-eo-sat/Fig_6.jpg" width="526" alt="Fig_2"></p>
