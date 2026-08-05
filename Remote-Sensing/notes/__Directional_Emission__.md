
Suppose a small surface $dA$ is emitting rays in all direction with varying "strength" (no. of photons per sec).

How do we capture this directionality in "strength" ?

We now define a metric called "Directional emission".

<p align="left">  <img src="../images/directional-emission/Fig_1.jpg" width="196" alt="Fig_1"></p>
$D_\vec{r} \rightarrow f(\vec{r})$   
To quantify strength in direction $\vec{r}$ we measure power emitted ($d\phi$)  inside some small solid angle $d\Omega$ (which quantifies the "conical spread").

So,
 $D_\vec{r} =   (d\phi/d\Omega)_{\vec{r}}$ 

Since the rays inside a solid angle remain inside it (provided no external influence that causes bending) this is a reasonable metric.

---

Now, imagine $(d\phi/d\Omega)_{\vec{r}}$ emitted by $dA$ is as such

<p align="left">  <img src="../images/directional-emission/Fig_2.jpg" width="226" alt="Fig_2"></p>
where the vectors represent the "strength" in that direction. The bolder ones have greater magnitude. 

Suppose another $dA$ is present next to it with similar "hemisphere of emittance" / "directional emittance" .If the $dA$'s are very close we can consider their emissions as being superimposed.

Hence we can consider a proportionality of $d\phi$ with $dA$ for a given direction.
So we modify our metric as:
 $D_\vec{r} =   (d\phi/d\Omega)_{\vec{r}}/dA$

 \#This seems like a perfectly reasonable metric that can be defined on a point and that captures the directional variability of emission strength from that point.

 \#Why do we need the $\cos\theta$ term?
 