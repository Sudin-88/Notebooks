
Doesn't the inherent nature of rough terrain of earth change the ground footprint size of a pixel appreciably? Let's find out:

We have the relation:

$$
{dA_s}= \left(\frac{z}{f}\right)^2 \frac{\cos\alpha}{\cos\theta} dA_i
$$
Assume a flat terrain and at-nadir view $\implies$ $\cos\theta$ =1  
Assume a single detector capturing the image so the $\cos\alpha$ term is 1 for that detector (on center detector in case of pushbroom )

So,
$$
{dA_s}= \left(\frac{dA_i}{f^2}\right) z^2
$$
$dA_i$ and $f$ is constant giving us $dA_S$ $\rightarrow f(z)$ 
Now, $$
\frac{d(dA_S)}{dz} = \left(\frac{dAi}{f^2}\right) 2z
$$
First order Taylor expansion gives:
$$
\Delta dAs = \left(\frac{dAi}{f^2}\right) 2z \,\,\Delta z
$$

*(is ignoring the higher order terms valid here? satisfies those remainder tests?? Bit fuzzy with the concepts currently maybe try out later)(local pdf/folder hera)
divide by $\displaystyle dAs_{at \,certain\, z}$
$$
\frac{\Delta dAs}{dAs} = \left(\frac{dAi}{f^2}\right) \frac {2z}{dAs} \,\,\Delta z
$$
$$
\frac{\Delta dAs}{dAs} = \left(\frac{dAi}{f^2}\right) \frac {2z}{\frac{dAi}{f^2}z^2} \,\,\Delta z
$$
$$
\frac{\Delta dAs}{dAs_{at\,certain\,z}} = 2\frac{\Delta z}{z}
$$
Suppose z=705 km (Terra) and $\Delta z = \pm$ 5 km (quite big)
$\implies$ $\displaystyle \frac{\Delta z}{z} = 0.71$%

$\implies$ $\displaystyle \frac{\Delta dAs}{dAs} = 1.42$ % 

Suppose $dAs = 250^2m^2$ (MODIS)

$Consider \,\,z= +ve$
$\Delta(dAs )= 1.42\% * 250^2 m^2$
$dAs_2-dAs_1=250^2*1.42\%$
$dAs_2=250^2*1.42\%+dAs_1$
$dAs_2=887.5+62500=63387.5$
$l_{s2}=251.76m$


$Consider \,\,z= -ve$
$\Delta(dAs )= 1.42\% * 250^2 m^2$
$-(dAs_2-dAs_1)=250^2*1.42\%$
$dAs_2=-250^2*1.42\%+dAs_1$
$dAs_2=-887.5+62500=61612.5$
$l_{s2}=248.21m$

Even a quite appreciably change in altitude ($\pm5\,km$) doesn't really change the footprint by much.
On second thoughts, this works even for the off-nadir view provided that the scan angle , slope and aspect of the terrain  (all which contribute to $\cos\theta$)  remains constant. So we only view the variation w.r.t the elevation.





