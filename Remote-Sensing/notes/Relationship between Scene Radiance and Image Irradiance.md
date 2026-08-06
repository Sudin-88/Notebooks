

<p align="center">  <img src="../images/relationship-between-scene-ddd/Fig_1.jpg" width="426" alt="Fig_1"></p>


\#Scene Radiance:
$$
L= \frac{d\phi}{(dA_s\cos\theta) \, d\omega_L}
$$

where ,$dA_S\cos \theta$ is the projected area as seen from the lens
and ,$d\phi$ is the energy emitted(per sec) inside the dotted cone by $dA_s$


So, flux received by the lens from $dA_S$ :
$$
d\phi=L(dA_S\cos\theta)d\omega_L \tag{1}
$$

\#The points from $dA_s$ will be mapped to the corresponding points in the image plane $dA_i$  by the lens.

So, image irradiance in $dA_i$ is,
$$
E=d\phi/dA_i \tag{2}
$$ 
Equating (1) and (2) gives us:
$E\,\,dA_i=L(dA_s\cos\theta)d\omega_L$ which gives,
$$
E=L(\frac{dA_s}{dA_i}\cos\theta)d\omega_L
$$

Now, Let's draw the object to image mapping done by the lens
(We will now find the relation between object size and the size of image mapping the optical system produces on our image plane.)


<p align="center">  <img src="../images/relationship-between-scene-ddd/Fig_2.jpg" width="426" alt="Fig_2"></p>


Here,
$d\omega_i$ = $d\omega_s$ 
(spherical center at the optical center)
(No bending occurs at the optical center hence the solid angles are equal there. The outgoing ray is simply the continuation of the incoming ray without bending)

In case of $d\omega_i$ :

<img src="../images/relationship-between-scene-ddd/Fig_3.jpg" width="226" alt="Fig_3">

Note that the figure is valid when the image plane is perpendicular to the optical axis.
$$
d\omega_i=\frac{dA_i\cos\alpha}{(f/\cos\alpha)^2}
$$

In case of $d\omega_s$:

<img src="../images/relationship-between-scene-ddd/Fig_4.jpg" width="196" alt="Fig_4">

$$
d\omega_s=\frac{dA_s\cos\theta}{(z/\cos\alpha)^2}
$$Equating them to get,
$$
\frac{dA_i\cos\alpha}{(f/\cos\alpha)^2}=\frac{dA_s\cos\theta}{(z/\cos\alpha)^2}
$$
$$
\frac{dA_s}{dA_i}= \left(\frac{z}{f}\right)^2 \frac{\cos\alpha}{\cos\theta} \tag{3}
$$Now, Let's find an equation for $dw_L$


$$
d\omega_L=dA/r^2
$$ $$
d\omega_L= \frac{(\pi d^2/4)\cos\alpha}{(z/\cos\alpha)^2} \tag{4}
$$
The 'd' here is the aperture of the lens.

<p align="center">  
<img src="../images/relationship-between-scene-ddd/Fig_5.jpg" width="326" alt="Fig_5">
</p>



Now, Substitute (3) and (4) in the E to get:
$$
E=L(z/f)^2(\cos\alpha/\cos\theta)\cos\theta \,d\omega_L
$$
Notice the two $\cos\theta$ term here. The denominator one is from the object/lens/image geometry while the numerator one is from the definition of radiance.
$$
E=L(\pi/4)\left(\frac{d}{f}\right)^2\cos^4\alpha
$$
Here, E is the irradiance in the image plane caused by the scene radiance L due to the the optical system having property (d/f) (Note that f/d is called the f-number of the optical system)

