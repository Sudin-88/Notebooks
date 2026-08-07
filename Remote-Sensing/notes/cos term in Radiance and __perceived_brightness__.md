
Now that we have defined our metric , the "Directional Emission" let's find a relation between that and the image irradiance.

The figure is same as before (from the "Relationship between Scene Radiance and Image Irradiance" note) and the chain of equations are same too, finally giving us

<p align="center">  <img src="../images/cos-term-in-radiance/Fig_1.jpg" width="426" alt="Fig_1"></p>

$$
E=D_\vec{r}(\pi/4)\left(\frac{d}{f}\right)^2(\cos^4\alpha/\cos\theta)
$$

d/f is the optical constant
$\alpha$ assume constant
$$
E=\frac{D_\vec{r}\,\,c}{\cos\theta}
$$

$$
\frac{d\phi}{dA_i}=\frac{D_\vec{r}\,\,c}{\cos\theta}
$$

$\rightarrow$ Now  suppose that $D_\vec{r}$  is constant. Meaning $\displaystyle\frac{d\phi/dA_s}{d\Omega}$ is constant, which means in this hemisphere of constant radius if we take a constant patch area $\Delta S$ anywhere we get same $d\phi$. 

<p align="left">  <img src="../images/cos-term-in-radiance/Fig_2.jpg" width="266" alt="Fig_2"></p>

$\rightarrow$ Does this mean that we perceive equal brightness when we view $dA_s$ from  $\Delta S_1$ and  $\Delta S_2$ ? $\rightarrow$ No
$\rightarrow$ The perception of brightness is dependent on $\displaystyle\frac{d\phi}{dA_i}$ i.e. E. A smaller $dA_i$ receiving same $d\phi$ will be brighter than one with bigger $dA_i$ .
$\rightarrow$ As $\theta \uparrow$  , $\cos\theta\downarrow$ the perceived brightness will go up.
$\rightarrow$ This $\cos\theta$ term is related to the area of the $dA_s$ that we perceive (as showed on the note "Area of da_s that we perceive"), as $\theta \uparrow$ we see less area of $dA_s$ but receive the same  $\left(\displaystyle\frac{d\phi/dA_s}{d\Omega}\right)$ hence we see it as more bright.

<p align="center">  
<img src="../images/cos-term-in-radiance/Fig_3.jpg" width="356" alt="Fig_3">
<img src="../images/cos-term-in-radiance/Fig_4.jpg" width="316" alt="Fig_4">
</p>

$\rightarrow$ So this quantity $(D_\vec{r}/\cos\theta)$ is related to our perception of brightness (in case of retina being the image scene).
$\rightarrow$ So we can now say that this quantity (called radiance) measures "perceived brightness"
$\rightarrow$ So two arrangements producing same L irrespective of varying $d\phi$, $\cos\theta$, $d\Omega$ are perceived the same in terms of brightness
