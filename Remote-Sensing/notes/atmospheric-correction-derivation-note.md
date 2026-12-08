[1.Derivation based on Prof.Eswar's Lectures](#section-1)<br>[2.Modification of the derivation to match the 6SV equation](#section-2)<br>[3.The correction coefficients](#section-3)<br>[4.References](#section-4)<br>[5.Additional stuff (5.1 Path radiance and its parameters)](#section-5)<br>[6.Unresolved Discussion regarding adjacency effect and heterogeneous surfaces](#section-6)

## Section 1
### Derivation based on Prof. Eswar's Lectures(13-14): 

<p align="center">  <img src="../images/correction-equation/Fig_1.png" width="450" alt="Fig_1"></p>

The various paths are:<br>1.Direct radiation from the sun interacting with the terrain and reaching the sensor. <br>(Diffuse skylight - Radiation that remains scattered throughout the atmosphere contributes to Path 2 and Path 3)<br>2.Path radiance<br>3.Reflected Diffuse skylight(radiation that remains scattered throughout the atmosphere)<br>4.Reflection from neighboring features.(Adjacency effects) <br>5.Energy from multiple reflections. 


Information about the target area is contained  in Path 1, Path 3 and Path 5.<br>Path 5 is  difficult to model and is quite small due to energy loss during multiple reflections so it is neglected.<br>Things like how the surrounding terrain is oriented and what fraction of light falls on from different features etc is quite difficult to model.<br>Path 4 is also neglected for this derivation.

So the path we are considering in this derivation is Path 1(Direct), Path 2(Path rad.) and Path 3(Reflected diffuse).<br>i.e $L_{sat} = L_{direct} + L_{diffuse} + L_{path}$

Note that we are working with the radiation reaching the sensor at shorter wavelengths (Visible, NIR, SWIR) ($\lambda < 3  \mu m$).<br>For longer wavelengths ($8 \mu m < \lambda < 14  \mu m$) solar incoming radiation is negligible compared to thermal radiation of the earth and atmosphere and a different treatment is required. And for the wavelength in the middle ($3  \mu m < \lambda < 5  \mu m$) there is both solar and thermal contribution of earth during the day and only thermal during night.<br>Note that, there is no atmospheric window between $5  \mu m$ and $8  \mu m$.<br>A short overview is [here (Scanned).](../documents/radiation-reaching-at-longer-wavelengths.pdf)

For shorter wavelengths only the solar reflectance is considered as:
<p align="center">  <img src="../images/correction-equation/Fig_2.png" width="550" alt="Fig_2"></p>

Derivation of  the reflectance equation:

Firstly,<br>Finding out E(reaching the earth):<br>1.Energy emitted by sun in a particular interval $\Delta \lambda$ is given by planks law:

$\int_{\lambda}^{\lambda + \Delta\lambda} M(\lambda, T)\, d\lambda \rightarrow M_{\Delta\lambda}\; \text{W/m}^2$ where $M(\lambda, T)$ is $W/m^2/m$

Multiply by the area of the surface of sun to find  out the total power emitted by the sun in the wavelength interval.
The distance between the sun and the earth is far enough to consider that the rays reach in a parallel fashion.
Divide by the area of the sphere constructed by the radius $d_{avg}$ centered at the sun to get the per m2 power reaching the earth as:

$E_{\lambda}^0 = \displaystyle \frac{M_{\Delta\lambda} \times {\text{Surface area of sun}}}{4\pi d_{\text{avg}}^2}$ is the power reaching the earth for certain $\Delta \lambda$ centered at $\lambda$


... Full derivation on the scanned notes: [Scanned](../documents/lambertian-atmospheric-correction.pdf)<br>(type it out someday or use llm aile lai leave it)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

The final equation is:

$\displaystyle \rho (x,y,\lambda) = \frac{\pi (L_{sat} - L_{path})}{\tau_v \left\{ \frac{E_{sun}}{d_f^2} \cos[\theta (x,y)] \tau_s + E_{down} \right\}}$

$\lambda$ denotes that all the variables are associated with a  particular interval $\Delta \lambda$ with the central wavelength $\lambda$.<br>$L_{sat}$ and $L_{path}$ are radiance recorded by the satellite and the path radiance resp.<br>$\frac{E_{sun}}{d_f^2}$ is the power per unit area reaching the earth after correction for the earth-sun distance through the correction factor $d_f$<br>$E_{down}$ is the diffuse irradiance falling on the target surface.<br>$\tau_s$ is the downward transmittance and $\tau_v$ is the upward transmittance (different due to varying path length)<br>$\theta (x,y)$ is the angle between the local surface normal and the solar vector.<br>

Note that during the L1 and L2 processing detailed topographic information is not used so that the exact  $\theta(x,y)$ between solar vector and local normal is not used. A flat terrain is assumed so that $\theta (x,y)$ becomes the solar zenith angle $\theta_s (x,y)$. <br>Topographic correction is done later if required to correct for this error.

Also note that lambertian surface is assumed during the derivation.

Also note that by setting $L_{path} = 0$ and $\tau_s = \tau_v = 1$ (no transmission loss) and $E_{down} = 0$ we get $\displaystyle \rho = \frac{\pi L_{sat}}{E_{sun}/d_f^2 \cos\theta_s}$ which is the TOA reflectance.


## Section 2
### Modification  of  the derivation to match the 6SV equation:

The Version 3 user guide (Vermote et al., 2006) describes the atmospheric correction scheme as follows:

2.6. Atmospheric correction scheme<br>An input parameter allows activating atmospheric correction mode. In this case, the ground is considered to be Lambertian, and as the atmospheric conditions are known, the code retrieves the atmospherically corrected reflectance value $\rho_{ac}$ that will produce the reflectance (or the radiance) equal to the apparent reflectance $\rho_i^*$ (Eq. (1)) (or apparent radiance) entered as input.<br>Following Eq. (5), $\rho_{ac}$ can be determined as: <br>$\rho_{ac}(\theta_s, \theta_v, \phi_s - \phi_v) =\displaystyle \frac{\rho'_{ac}}{1 + \rho'_{ac} s} \quad \text{(28)}$<br>

$\rho'_{ac} = \displaystyle \frac{\displaystyle \frac{\rho_i^*(\theta_s, \theta_v, \phi_s - \phi_v)}{Tg} - \rho_a(\theta_s, \theta_v, \phi_s - \phi_v)}{T(\theta_s)T(\theta_v)} \quad \text{(29)}$

where $\rho_i^*$ is the input parameter and where all the other parameters are computed in the atmospheric conditions described by the user.<br>(Note that while it is stated that "following eq 5 eq 28 is obtained" there is no Tg in equation 5.")

Let's try to build up to Eq. (28) and Eq. (29).<br>Let's try to derive Eq. (5) first:
 
Under "2.Scattering effects, 2.1 Case of Lambertian uniform target" assumptions of uniform lambertian surface,horizontally uniform atmosphere and expression of measured quantities in equivalent reflectance given by $\displaystyle \rho*= \frac{\pi L}{\mu_s E_s}$ is mentioned where L is measured radiance, $E_s$ is solar flux at TOA and $\mu_s = \cos(\theta_s)$ where $\theta_s$ is the sun zenith angle.<br><br>It is stated that absorption problems are not considered in this part.
 
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
<br>I now try to reconcile the 6SV equations given directly in the user guide with the derivation I learned:

6SV includes Path 4 (Adjacency effects) too. So the equation we will be dealing with becomes:<br>$L_{sat} = (L_{direct} + L_{diffuse})_{target} + (L_{direct} + L_{diffuse})_{adj} + L_{path}$

For target surface:<br>From the scanned notes (assume flat surface so that we only deal with $\theta_s$ and not $\theta$):<br>$\displaystyle L_{direct} = \frac{\rho_c \tau_v \tau_s E^0 \cos(\theta_s)}{\pi}$ and $\displaystyle L_{diffuse} = \frac{\rho_c \tau_v  E^d }{\pi}$<br>where $\rho_c$ is the reflectance of the target area and $E^d$ is the diffuse irradiance.

Both of these can be combined to get:<br>$L_{surface} = L_{direct} + L_{diffuse} =\displaystyle \frac{(\rho_c \tau_v)(\tau_s E^0\cos (\theta_s) + E^d)}{\pi} = \frac{(\rho_c \tau_v)(E'_0)}{\pi}$

where,<br>$\tau_s E^0\cos (\theta_s) + E^d = E'_0$ is the total surface irradiance.


Vermote et al. (1997) defines the spherical albedo 'S' as the normalized irradiance backscattered by the atmosphere
when the input irradiance at the bottom is isotropic.<br>So, $(S \rho_c\,E'_0)$ is the additional irradiance contributed by the exitance $(\rho_c \, E'_0)$.<br>That irradiance is  reflected by the surface to contribute exitance given by $ \rho_c (S \rho_c\,E'_0)$ which produces the additional irradiance given by $S (\rho_c (S \rho_c\,E'_0))$. 

This successive interaction between the surface and atmosphere is modeled as: <br>$L$ here is the radiance received by the satellite, hence $\tau_v$ is present.



$\displaystyle L_1 = \frac{(\rho_c\,\tau_v)\,E'_0}{\pi}\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,\,$(no  backscattered component present)<br>
$\displaystyle L_2 = \frac{(\rho_c\,\tau_v)\,(S\rho_c E'_0)}{\pi} = L_1\,(S\rho_c) \,\,\,\,\,\,\,\,\,\,\,$(due to irradiance from first reflection by atmosphere)<br>
$\displaystyle L_3 = \frac{(\rho_c\,\tau_v)\,(S\rho_c)^2 E'_0}{\pi} = L_1\,(S\rho_c)^2 \,\,\,\,\,$(due to irradiance from 2nd reflection by atmosphere)<br>
$\displaystyle L_n = \frac{(\rho_c\,\tau_v)\,(S\rho_c)^{n-1} E'_0}{\pi} = L_1\,(S\rho_c)^{n-1}$

$\displaystyle \sum_{n=1}^{\infty} L_n = \frac{\rho_c\,\tau_v\,E'_0}{\pi}\left[1 + S\rho_c + (S\rho_c)^2 + \dots\right] = \frac{\rho_c\,\tau_v\,E'_0}{\pi\,(1 - S\rho_c)}$


So we modify the $L_{surface}$ term to include this successive reflection phenomena:<br>$\displaystyle L_{surface} = L_{direct} + L_{diffuse} = \frac{(\rho_c \tau_v)(E'_0)}{\pi (1-S \rho_c)}$

An additional factor $\displaystyle \frac{1}{1-S \rho_c}$ appears in $L_{surface}$ due to this phenomena.


Now,<br>Consider that the reflectance of the surface adjacent to our target is $\rho_e$ then applying similar logic we can arrive at:

$L_{adj} = (L_{direct} + L_{diffuse})_{adj} =\displaystyle \frac{(\rho_e t_d(\theta_v))(\tau_s E^0\cos (\theta_s) + E^d)}{\pi} = \frac{(\rho_e t_d(\theta_v))(E'_0)}{\pi (1-S \rho_e)}$

Note that this equation $L_{adj}$ is written solely based on the fact that using it during the derivation replicates the final equations in the 6S user manual and a more authoritative source is desired but not sought currently due to time constraints.

Note that a separate upward transmittance value $t_d (\theta_v)$ is used here but a separate solar zenith and downward transmittance is not used.
- Probably because solar zenith doesn't vary much around the target surface which contributes to this adjacency effect ?
- Also how far from the target do we get the adjacency effect ?
- Also note that only one reflectance $\rho_e$ is given for the environment of the target. An aggregate value in case of   extreme heterogeneity in surface reflectance around the target?
- Also why doesn't $(S \rho_c\,E'_0)$ , the backscattered portions associated with the target surface contribute to the successive irradiances of the environment and vice versa? Is it a localized effect i.e 'S' fraction is reflected by the atmosphere near the land surface so surfaces far away doesn't contribute much?
- These questions are not explored for now.

Now,<br>$L_{sat} = (L_{direct} + L_{diffuse})_{target} + (L_{direct} + L_{diffuse})_{adj} + L_{path}$ 

$\displaystyle L_{sat} =  L_{path} +  \frac{(\rho_c \tau_v)(E'_0)}{\pi (1-S \rho_c)} + \frac{(\rho_e t_d(\theta_v))(E'_0)}{\pi (1-S \rho_e)}$

For the simple case of uniform surface reflectance case which is also implemented in Vermote et al. (2016). $\rho_c = \rho_e$.[See section 6 for some comments]

 
$\displaystyle L_{sat} =  L_{path} +  \frac{\rho E'_0 }{\pi (1-\rho S)} (\tau_v + t_d(\theta_v))$

$\displaystyle L_{sat} =  L_{path} +  \frac{\rho (\tau_s E^0\cos (\theta_s) + E^d) }{\pi (1-\rho S)} (\tau_v + t_d(\theta_v))$

multiply by $\displaystyle \frac{\pi}{\cos(\theta_s)E^0}$ to get the values in terms of equivalent reflectance $\displaystyle \rho*= \frac{\pi L}{\mu_s E^0}$:

$\displaystyle \rho_{app} = \rho_{path} +  \frac{\rho \left(\tau_s + \frac{E^d}{E^0 \cos(\theta_s)}\right) }{ (1-\rho S)} (\tau_v + t_d(\theta_v))$

where, $\rho_{app}$ is the apparent reflectance

Now let's connect this with the 6S user guide:

1\.<br>$\displaystyle \frac{E^d}{E^0 \cos(\theta_s)} = t_d(\theta_s) \rightarrow \frac{E_{sol}^\text{diff}}{\mu_s E_s}$ where $E_{sol}^\text{diff}$ is called "downward diffuse solar irradiance" which is a function of solar zenith and $t_d(\theta_s)$ is called the diffuse transmittance factor defined as above. The dependence on solar zenith is probably due to the change in path length the solar rays travel hence the amount of scattering .


2\.<br>$\tau_s$ is given as $e^{-\tau/\mu_s}$ , where $\tau$ is the optical thickness of the atmosphere.<br>Notice the dependence on the solar zenith angle $(\tau_s (\theta_s))$ even though not explicitly stated as in case of $E_d$. <br>$\theta_s \uparrow \implies \cos(\theta_s) \downarrow \implies \tau/\mu_s \uparrow \implies \tau_s \downarrow$<br>This is also due to increase in path length.<br>(Unresolved things in notecopy and printed 6s user guide not written here)


3.<br>The total transmittance $T(\theta_s)$ is defined as $T(\theta_s) = e^{-\tau/\mu_s} + t_d (\theta_s)$ and the other two terms are written as  
$T(\theta_v)$ = $(\tau_v + t_d(\theta_v))$ with $\tau_v = e^{-\tau/\mu_v}$


So the equation
$\displaystyle \rho_{app} = \rho_{path} +  \frac{\rho \left(\tau_s + \frac{E^d}{E^0 \cos(\theta_s)}\right) }{ (1-\rho S)} (\tau_v + t_d(\theta_v))$

becomes:

$\displaystyle \rho_{app} = \rho_{path} +  \frac{\rho}{ (1-\rho S)} T(\theta_s) T(\theta_v)$

which is the Eq. (5) in the User's manual.<br>This includes solely the scattering effects of atmosphere.

To account for the absorption part R.H.S is multiplied by a correction factor $T_g$ (g $\rightarrow$ gaseous absorption) (Pg 6). 
Note that  due to $T_g$ which is probably less than one the apparent reflection is reduced.<br>The reason for separation of absorption and scattering effects instead of using a single transmittance value in the formulation of 6S  is unknown currently and is not explored for now.

 So, the equation becomes:<br>$\displaystyle \rho_{app} = Tg \left[\,\rho_{path} +  \frac{\rho}{ (1-\rho S)} T(\theta_s) T(\theta_v)\,\right]$

$\displaystyle \frac{\rho_{app}}{T_g} - \rho_{path} = \frac{\rho}{1-\rho S} T(\theta_v)T(\theta_s)$

$\displaystyle\frac{\displaystyle \frac{\rho_{app}}{T_g} - \rho_{path}}{T(\theta_v)T(\theta_s)} = \frac{\rho}{1-\rho S}$

L.H.S is determinable. $\rho_{app}$ is input and the other three terms are computed by the model according to the atmospheric conditions described by the user. 

Let L.H.S = $\rho'_{ac}$ and the actual reflectance $\rho = \rho_{ac}$ (probably ac $\rightarrow$ atmospherically corrected).

$\displaystyle \rho'_{ac} = \frac{\rho_{ac}}{1-\rho_{ac} \,S}$

$\rho'_{ac} - (\rho_{ac}\, S)\rho'_{ac} = \rho_{ac}$

$\rho'_{ac} = \rho_{ac}  + \rho_{ac}  (\rho'_{ac} S)$

$\rho'_{ac} = \rho_{ac}  (1+\rho'_{ac} S)$

$\displaystyle \rho_{ac}  = \frac{\rho'_{ac}}{1+\rho'_{ac} S}$

This constitutes Eq. (28) and Eq. (29) in the 6S user guide.


##  Section 3
### The correction coefficients

From the output of 6S simulation:
The atmospherically corrected reflectance $\displaystyle acr = \frac{y}{1+y x_c}$

This implies $x_c = S$ and $y = \rho'_{ac}$<br>
$\displaystyle \implies y = \rho'_{ac} = \frac{\displaystyle \frac{\rho_{app}}{T_g} - \rho_{path}}{T(\theta_v)T(\theta_s)} = \frac{\displaystyle \frac{\left(\dfrac{\pi L_{\text{sat}}}{\mu_s E_s}\right)}{T_g} - \rho_{path}}{T(\theta_v)T(\theta_s)}$

$\implies y = \left( \dfrac{\pi}{\mu_s E_s T_g T(\theta_v)T(\theta_s)} \right) L_{\text{sat}} - \left( \dfrac{\rho_{\text{path}}}{T(\theta_v)T(\theta_s)} \right)$

$\implies y = x_a L_{sat} - x_b$

So the coefficients are :<br>$x_a = \left( \dfrac{\pi}{\mu_s E_s T_g T(\theta_v)T(\theta_s)} \right)$ which includes all the transmittance terms.

$x_b = \left( \dfrac{\rho_{\text{path}}}{T(\theta_v)T(\theta_s)} \right)$ which is associated with the path radiance.

$x_c =S$ the spherical albedo.


##  Section 4
### References

Vermote, E., Justice, C., Claverie, M., & Franch, B. (2016). Preliminary analysis of the performance of the Landsat 8/OLI land surface reflectance product. Remote Sensing of Environment, 185, 46–56.

Vermote, E., Roger, J. C., Tanré, D., Deuzé, J. L., Herman, M., Morcrette, J. J., & Kotchenova, S. Y. (2006). Second simulation of a satellite signal in the solar spectrum—Vector (6SV): 6S user guide, version 3. https://salsa.umd.edu/files/6S/6S_Manual_Part_1.pdf

Vermote, E. F., Tanré, D., Deuzé, J. L., Herman, M., & Morcrette, J.-J. (1997). Second simulation of the satellite signal in the solar spectrum, 6S: An overview. IEEE Transactions on Geoscience and Remote Sensing, 35(3), 675-686.


##  Section 5
### Additional stuff

5.1 Parameters of path radiance:<br>Note that $\rho_{path}$ is represented by $\rho_{path}(\theta_s,\theta_v,\phi_s-\phi_v)$. Notice how this form is similar to the BRDF of a rotationally symmetric surface (isotropic surface) $f(\theta_i,\theta_r,\phi_i-\phi_r)$. (Youtube FPCV: BRDF Prof. Shree Nayar)<br>Does the path radiance behave this way though?<br>Is it due to "horizontally uniform" atmosphere assumption that was done in section 2.1 so that symmetry around a certain vertical axis is maintained due to the horizontal uniformity of the atmosphere?<br>Probably yes.<br>The dependence on $\theta_s$ also makes sense. Larger the zenith angle more the scattering and more the path length and more the scattering leading to higher path radiance. The exact relationship which might not be this simple is currently not sought.<br>Similar path length argument for $\theta_v$.


##  Section 6
### Unresolved Discussion regarding adjacency effect and heterogeneous surfaces

1.\
In Vermote et al. (2016) it is mentioned that the approach they use is limited to uniform and flat target and that for heterogenous landscapes, adjacency effect can be corrected in subsequent effect. In section 2.1 they present the formula for lambertian case mentioning no adjacency effects.<br>Note that we do have adjacency effect ( Path 4 , $t_d(\theta_v)$ ) even when the surface is uniform in this derivation. 
It seems that the term "adjacency effect" they mention actually relates to "environmental effects" in 6SV and not the path 4 term which I call adjacency effect here.<br>They probably mention just the heterogeneous case as adjacency effect because when the surface is uniform, the reflection from environment is also a useful component (Vermote et al., 2006) and setting $\rho_e = \rho_c$ results in a quite simple equation compared to the heterogenous case where a separate definition for $\rho_e$ is required ??? (Vermote et al., 1997)<br>(side note: 2016 paper cites 2003 paper for adjacency effect and how it improves quality; check that out someday,the wait time to download this book chapter is ridiculous though, also check this out seems nice: https://doi.org/10.1016/j.scitotenv.2025.180769)

2.\
Also note that this derivation doesn't correctly result in the general non-uniform case of equation 7 in Vermote et al., (2006). Further study of how $\rho_e$ is defined and used is required before attempting to derive one rigorously.<br>(side note: check out relevant sections in 1997 paper too instead of only 2006 user guide )











