<p align="center">  <img src="../images/gifov/Fig_1.jpg" width="756" alt="Fig_1"></p>

Notice, how the terrain slope with respect to the horizontal is constant but the aspect of the terrain changes the footprint size and the $\cos\theta$ (The angle between the surface normal and the viewing center ray.)


 We have,
 $$
\frac{dA_s}{dA_i}= \left(\frac{z}{f}\right)^2 \frac{\cos\alpha}{\cos\theta}
$$
 Taking $z,f, \alpha,dA_i$ constant we get
 $$
dAs \rightarrow f(\theta)
$$
 $$
\frac{d(dAs)}{d\theta} = (z/f)^2\cos\alpha \,dAi \,\sec\theta \tan\theta
$$
 Divide by $dAs$ and performing the first order taylor expansion gives:
 
$$
\frac{\Delta (dAs)}{(dAs)_{\theta}} = \frac{(z/f)^2\cos\alpha \,dAi \,\sec\theta \tan\theta \Delta\theta}{(z/f)^2\cos\alpha\,dAi \,\sec\theta}
$$

$$
\frac{\Delta (dAs)}{(dAs)_{\theta}} =\tan\theta \,\,\Delta \theta
$$
 For certain $\Delta \theta$ and $(dAs)_{\theta}$ , $dAs$ at certain $\theta$
 $\tan \theta \uparrow\, as \,\,\,\theta \uparrow \implies \Delta dAs \uparrow$
 
 Assuming the aspect is constant, area in higher sloped region are very sensitive to changes in $\theta$. Small change in $\theta$ at high sloped region can bring big changes in footprint area compare to same change in $\theta$ at low sloped area.

 \# Gentle slope (assume aspect is constant)
 $\theta = 10^\circ \,\,and\,\,\,  \Delta\theta = +5^\circ = +0.087 \,rad$
 $\Delta dAs = \tan10^\circ * 0.0873\,\,dAs$
 $\Delta dAs/dAs = 1.54 \%$
$(dAs)_2=1.54\%*250^2+250^2$
$(ls)_2=251.9m$ (equivalent square length because the area isn't really square)


\# Mountain slope (assume aspect is constant)
 $\theta = 45^\circ \,\,and\,\,\,  \Delta\theta = +5^\circ = +0.087 \,rad$
 $\Delta dAs = \tan45^\circ * 0.0873\,\,dAs$
$(dAs)_2=0.087*250^2+250^2$
$(ls)_2=260.64m$ (equivalent square length because the area isn't really square)





\#The above shows how sensitive the area is to $\theta$ .Now let's compare both of these cases with the horizontal case.
Assume the scan angle is fixed and that the $\theta$ changes only due to terrain slope.

Let $dA_{S1}=250*250, \,\theta_1=0^\circ$
$\displaystyle (dA_s)_1= \left(\frac{z}{f}\right)^2 \frac{\cos\alpha \,\,dAi}{\cos\theta_1} = 250*250$
All terms except $\cos\theta_1$ are constant.


Now,
$\displaystyle (dA_s)_2= \left(\frac{z}{f}\right)^2 \frac{\cos\alpha \,\,dAi}{\cos\theta_2}$

where, $\theta_2=45^\circ$


Dividing them we get,
$\displaystyle(dAs)_2 = \frac{\cos\theta_1}{\cos\theta_2}(dAs)_1$

$\displaystyle(dAs)_2 = 1.41*250*250$
$\displaystyle(dAs)_2 = 297*297$

A difference of $47m$ is quite substantial.
The change in terrain slope is more important to consider than the change in elevation of the earth's features it seems.
