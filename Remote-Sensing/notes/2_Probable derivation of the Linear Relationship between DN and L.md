
The proportionality between $d\phi_i$ and L as shown earlier probably explains why the radiometric calibration equation i.e. the relationship between DN and radiance is linear.

We have already established that the power received in the image plane: $d\phi_i \propto L \implies d\phi_i=kL$ for a certain instance t.
For a certain integration time $\Delta \tau$ during which the detector collects photons from a moving ground footprint,
We have,
$\displaystyle dQ_{\Delta\tau}=\int_{t}^{t+\Delta\tau} \phi_i(t) \,dt$  
where  $dQ_{\Delta\tau}$ is the energy collected by the detector during that time.
(Note that the notation for the power received in the detector was changed from $d\phi_i$ to $\phi_i$)

Now, 
$\displaystyle \int_{t}^{t+\Delta\tau} kL(t)dt$ $=$ $\displaystyle \,\,k\int_{t}^{t+\Delta\tau} L(t)dt$

Here we define $L_{avg\_\Delta\tau}$ as:
$L_{avg\_\Delta\tau}$ $=$ $\displaystyle \,\,\frac{1}{\Delta\tau}\int_{t}^{t+\Delta\tau} L(t)dt$  i.e. the average radiance incident on the sensor associated with the area scanned during the integration time.

So that,
k$\displaystyle \int_{t}^{t+\Delta\tau} L(t)dt$ $=$ $kL_{avg\_\Delta\tau}\Delta\tau$
$\implies dQ_{\Delta\tau} =kL_{avg\_\Delta\tau}\Delta\tau$  

For constant integration time $\Delta\tau$
$dQ_{\Delta\tau} =k\,L_{avg\_\Delta\tau}$ 

Also, $dQ_{\Delta\tau} \propto N_{photons} \implies dQ_{\Delta\tau}=kN_{photons}$

And,
$N_{electrons} \propto N_{photons} \implies N_{electrons} =k N_{photons}$ but due to the \*dark current  we write
$N_{electrons} =k N_{photons}+ offset$ 
(Note that the proportionality I used is a extreme simplification. The real relation is quite complicated and is beyond me currently.)

"$Sensor\,\,response$ "$\propto N_{electrons} \implies$ "$Sensor\,\,response$" = $kN_{electrons}$  
("Sensor response" is vague I agree but no time to delve into sensor workings and electronics now. It's the voltage measured probably. *Need to verify though)

So now,
"$Sensor\,\, response$"  $=k N_{photons}+ offset$
"$Sensor\,\, response$"  $=k\,dQ_{\Delta\tau}+ offset$
"$Sensor\,\, response$"  $=k\,L_{avg\_\Delta\tau}+ offset$
  
After quantization based on the radiometric resolution the sensor response is the $Digital\,Number$.
So, $DN =k L_{avg\_\Delta\tau}+ offset$  which is the radiometric calibration equation.


\**Dark current is the relatively small electric current that flows through photosensitive devices even when no photons enter the device primarily due to thermal excitation of the electrons in the detector.
*Also it is suggested to me that the offset has other electronics contributions besides the dark current. But no modification done here due to inability to verify currently.

Joseph & Jeganathan " detector responsivity is usually given in V/(μJ/cm2)."
\*\*Refine this later after some verification.





