---
title: The Bridge Camera Problem
created: 2026-12-20
tags:
  - PersonalPost
  - Photography
summary: 
---

# Intro

I've been pretty interested in photography for years now, but have never had the time (or money!) to pursue it on the side. Recently, largely as a consequence of having a salary for the first time (I was too buried in academia in the past to have even internships) and *really* bad financial decisions, I have decided to upgrade my Canon SX40HS to a Sony RX10 III. That's still not a good camera, mind you! And it is used! 

Well, the Canon SX40HS is totally terrible, anyway. It's a bridge camera (which is essentially a fixed lens mirrorless camera) from the very start of the 2010s, and I initially bought a used, damaged version for &lt;$100! It was extremely on a budget at the time, but through hacking it (with [CHDK, who for some godforsaken reason are on fandom](https://chdk.fandom.com/wiki/CHDK)) was able to acquire RAW photos, which made it bearable. I used that camera to take pretty much every picture on my [instagram](https://www.instagram.com/siyuan.nyx/)

# Well, Why Bridge?

I also own a DSLR. It's modern enough, a Rebel T7, so not great but ehh it's certainly better than the SX40HS (APS-C sensor for one). So why don't I use it? Why did I insist on using the garbage 1/2.3 sensor on the SX40HS? Well, it was just a matter of convenience. I don't like having to spend a thousand dollars on a good lens, and bridge cameras, although clunky and having garbage sensors, tend to have both a. amazing telezoom lenses, because the manufacturer knows you will only ever have 1 lens and it better zoom, and b. fairly good lenses, given that once again, you will only ever have 1 lens and it better be good.

In many respects, the RX10 III's fixed lens is better than many thousand dollar lenses that can be equipped to the T7. So you don't have to carry a lens, you get good telephoto zoom (great for taking pictures of red pandas!), and the only trouble is that the sensor is *really* terrible

# The Math.

I've had a lot (probably far too many) side interests, which hopefully I'll be able to write about (can't wait for the history post or the EE post), but at one point I was interested in signals processing and photonics, which ended up leading into a published paper (a story for another time). But what's mainly the deal here is that a larger sensor does not equate necessarily to better image quality, and some of the results here lead to some pretty unintuitive results. 

Let's inspect the specific specs:

| Camera | Sensor Dimension | Sensor Size | Resolution | Pixel Dimension (Pitch) | Crop Factor |
| --- | --- | --- | --- | --- | --- |
| Canon SX40HS | 6.17 x 4.55 mm | 1/2.3" | 4000 x 3000 | 6.17 / 4000 = 1.54 µm | 5.62 |
| Sony RX10 III | 13.2 x 8.8 mm | 1" | 5472 x 3648 | 13.2 / 5472 = 2.41 µm | 2.7 |
| Canon Rebel T7 | 22.3 x 14.9 mm | APS-C | 6000 x 4000 | 22.3 / 6000 = 3.72 µm | 1.6 |

## Light collection!

I think by far the biggest factor in image quality, for me, (provided that you are allowed to capture in RAW, which all 3 of these can do if you give the SX40HS hacks) is light collection. Intuitively, the larger the sensor, the more light, and thus the better the image quality. Of course, the more light that each individual pixel collects, the better as well. This results in better PSNR, improved dynamic range, and just generally sharper images in my opinion (this is why your phone camera photos look like total garbgge despite being WAY higher resolution nominally in MP than these). But by what ratio, for these cameras? 

The aperture f-number is defined by 

$$
N=\frac{f}{D}
$$

where $D$ is the entrance pupil diameter, eg. by intuition, the approximate diameter of the aperture viewed from the object side of the lens. Therefore, with some rearrangement, we have that

$$
D=\frac{f}{N},A_{pupil}=\frac{\pi D^2}{4}=\frac{\pi f^2}{4N^2}
$$

Where $A_{pupil}$ is the area of the entrance pupil. We can compute these numbers for the cameras in question at telephoto distances (which is when noise is the most problematic for me) (let's provide the T7 with a 300mm f/5.6 lens, and a 400mm f/2.8 lens). Recall from the source of all knowledge the library of babel that the RX10 III has, at maximum telephoto, a 220mm f/4, and the SX40HS an equivalent 150.5mm f/5.6.

This results in some really interesting results:

| Camera | Focal Length | Aperture | $D$ | Total light collection area $A_{pupil}$ |
| --- | --- | --- | --- | --- |
| RX10 III | 220 mm | f/4 | 55 mm | 2376 mm^2 |
| SX40HS | 150.5 mm | f/5.6 | 25.9 mm | 529 mm^2 |
| T7 | 300 mm | f/5.6 | 53.6 mm | 2254 mm^2 |
| T7 | 400 mm | f/2.8 | 142.9 mm | 16029 mm^2 |

Well, obviously the T7 with a 400mm f/2.8 lens is going to be the best, but the RX10 III is actually better than the T7 with a 300mm f/5.6 lens! In fact, note that 

$$
\frac{A_{pupil,RX10III}}{A_{pupil,T7,300mm}}=\frac{2376}{2254}\approx 1.05
$$

so the RX10 III is actually collecting roughly 5.4% more light than the T7 with a 300mm f/5.6 lens, despite the fact that the T7 actually has a sensor around 3 times the size. Why is that? well, let's get into some more detail. The T7 is actually better here.

## Photon Collection and the Sensor Size (The Defense of the T7)

Suppose $L$ is the radiance of a uniform scene (I know, unrealistic) and $\tau$ the optical transmission coefficient. Under an ideal approximation, to make a long story of photonics short, the irradiance at the sensor is (by my understanding, anything in this article could just be wrong) 

$$
E=\frac{\pi L \tau}{4 N^2}
$$

Then, a sensor of area $A_s$ (s for sensor), exposed for some time $t$, thus receives energy proportional to 

$$
Q\propto \frac{\pi L \tau A_s t}{4 N^2}\propto \frac{\tau L A_s t}{N^2}
$$ 

If we ignore a bunch of extremely specific quantum physics, we can generally claim that this holds for detected photon generated electrons as well. Then if the cameras are shooting the exact same scene with the same framing, the same shutter speed, and the same f stop, then the ratio of photons collected by the sensors is

$$
\frac{Q_1}{Q_2}=\frac{A_{s,1}}{A_{s,2}}
$$

which specifically is of course

$$
\frac{Q_{T7}}{Q_{RX10III}}=\frac{A_{s,T7}}{A_{s,RX10III}}\approx \frac{332.27}{116.16}\approx 2.86
$$

In photographic stops (which are logarithmic), this is $\Delta EV=\lg(2.86)\approx 1.51$ stops, which is a pretty big advantage for the T7, actually.

To go a bit further, photon arrivals can be approximated by a Poisson process, which means that the variance of the number of photons collected is equal to the mean number of photons collected (eg $X\sim Pois(\mu)$). Barring a lot of statistics, it turns out that the SNR of a Poisson process is $\frac{\mu}{\sqrt{\mu}}=\sqrt{\mu}$. Generically, collecting twice as many photons improves SNR by a factor of the square root of two, not two itself. In our case, the T7 collects 2.86 times as many photons, which means that the SNR is improved by a factor of $\sqrt{2.86}\approx 1.69$, which can even be roughly eliminated by aperture adjustment. 

You can actually solve for the aperture that the Sony needs to match a specific Canon lens. For example, in our case, the Sony at an f/3.31 would match the T7 at f/5.6. 

Note that the above is generically true at all ranges. In fact, this is kind of exactly the quantifiable "sensor size advantage", which is to say that just by the nature of having a larger sensor, the T7 collects more photons, has a better SNR, and thus you have more control and more range in your light triangle settings. 

It turns out that at high telephoto distances, the RX10 III still works out to be better for much the same reason as worked above, initially. You can do some math with angular pixel density to work this out, but the Sony puts 13% more pixels on a distant object at 600mm equivalent as the T7 with the 300mm lens. Actually the SX40HS puts even more than the Sony does, but the SX40HS is a little bad and the optical information of the pixels are low quality enough that to the eye test they turn out worse.

# Conclusion

I think like, from the naked eye, the math is backed up in the sense that the RX10 III's photos look shockingly sharp compared to the T7, as long as you are at mid range or telephoto. Obviously the DSLR is better. We are not disputing this. But having a mirrorless camera with a fixed lens that you can buy for $500-600 is a pretty good deal, especially given how much a good lens at 300mm costs. The convenience is certainly there.

I was really surprised, to be honest, to check and see that at certain ranges the Sony appears to be better than the T7 in some metrics. Certainly a lot of it is in the lens, and we have not even accounted for how welded on and tuned it is, which leads to more "sharpness" that I feel I cannot get with the T7. 

I was also surprised that the advantage is only around 1.51 stops. I mean heavens, this is going from a 1 inch sensor to an APS-C sensor, which is a pretty big jump in size.

So consider a bridge camera! I think they are incredibly cheap, and "APS-C versus 1 inch" sounds way more dramatic than a 1.51 stop difference to me (or at least I was taught that it was disastrous to go to 1 inch from APS-C). I suppose if you have unlimited discretionary budget you ought to just get a better camera anyways, but that's all.

Thanks! Surely soon real article